from __future__ import annotations
import ipaddress, os, re
from datetime import datetime, timezone
from urllib.parse import urlparse
import requests
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, HttpUrl

app = FastAPI(title='N3Na3b API', version='1.0.0', description='Authorized Shodan-assisted OSINT workspace')
app.add_middleware(CORSMiddleware, allow_origins=os.getenv('CORS_ORIGINS','*').split(','), allow_methods=['GET','POST'], allow_headers=['*'])
ALLOWED = [x.strip().lower() for x in os.getenv('AUTHORIZED_SCOPES','').split(',') if x.strip()]

class SearchRequest(BaseModel):
    scope: str = Field(min_length=1, max_length=253)
    limit: int = Field(default=10, ge=1, le=50)
class ClaimRequest(BaseModel):
    claim: str = Field(min_length=8, max_length=2000)
    sources: list[HttpUrl] = Field(default_factory=list, max_length=20)
class SourceRequest(BaseModel):
    url: HttpUrl
    note: str = Field(default='', max_length=1000)

def normalize(value: str) -> str:
    value=value.strip().lower()
    if not value or any(c in value for c in ' \\t\\n;|\\\"\\'`$(){}'): raise HTTPException(400,'Provide one exact hostname, IP, or CIDR.')
    try: return str(ipaddress.ip_network(value, strict=False))
    except ValueError: pass
    try: return str(ipaddress.ip_address(value))
    except ValueError: pass
    if not re.fullmatch(r'(?=.{1,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?)(?:\\.(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?))*',value): raise HTTPException(400,'Invalid hostname or network scope.')
    return value

def authorized(scope: str) -> bool:
    for item in ALLOWED:
        try:
            if ipaddress.ip_network(scope,strict=False).subnet_of(ipaddress.ip_network(item,strict=False)): return True
        except ValueError:
            if scope == item or scope.endswith('.'+item): return True
    return False

@app.get('/api/health')
def health(): return {'status':'ok','version':'1.0.0','shodan_configured':bool(os.getenv('SHODAN_API_KEY')),'authorized_scopes_configured':bool(ALLOWED),'timestamp':datetime.now(timezone.utc).isoformat()}

@app.post('/api/shodan/search')
def shodan_search(body: SearchRequest):
    scope=normalize(body.scope)
    if not authorized(scope): raise HTTPException(403,'Scope is not on the server authorization allow-list. Only assess assets you own or are authorized to assess.')
    key=os.getenv('SHODAN_API_KEY')
    if not key: raise HTTPException(503,'Shodan API key is not configured on the server.')
    query=('hostname:'+scope) if re.fullmatch(r'[a-z0-9.-]+',scope) and not scope[0].isdigit() else ('net:'+scope)
    try:
        response=requests.get('https://api.shodan.io/shodan/host/search',params={'key':key,'query':query,'page':1},timeout=20)
        if response.status_code==401: raise HTTPException(502,'Shodan rejected the configured API key.')
        response.raise_for_status(); data=response.json()
    except requests.RequestException as exc: raise HTTPException(502,'Shodan request failed; check connectivity and API limits.') from exc
    matches=[]
    for item in data.get('matches',[])[:body.limit]:
        matches.append({k:item.get(k) for k in ['ip_str','port','transport','product','version','org','isp','hostnames','domains','timestamp']})
    return {'query':query,'total':data.get('total',len(matches)),'matches':matches,'notice':'Indexed metadata only; results may be stale and do not establish authorization or vulnerability.'}

@app.post('/api/claims/analyze')
def analyze_claim(body: ClaimRequest):
    return {'claim':body.claim,'assessment':'Unverified','confidence':'Not assessed','sources':[{'url':str(u),'status':'pending_manual_review'} for u in body.sources],'checklist':['Locate the original publication.','Check author expertise and date.','Find independent corroboration.','Search for credible contradictory evidence.','Record limitations and separate fact from inference.'],'warning':'This is a review planner, not an automated fact verdict.'}

@app.post('/api/sources/inspect')
def inspect_source(body: SourceRequest):
    parsed=urlparse(str(body.url))
    if parsed.scheme!='https': raise HTTPException(400,'Only HTTPS source URLs are accepted.')
    return {'url':str(body.url),'host':parsed.hostname,'note':body.note,'status':'queued_for_manual_review','captured_at':datetime.now(timezone.utc).isoformat()}


# Serve the responsive web/PWA client after API routes are registered.
from fastapi.staticfiles import StaticFiles
app.mount('/', StaticFiles(directory='web', html=True), name='web')
