import json, urllib.request, os
req=urllib.request.Request("https://api.github.com/repos/NeoFreeBird/app/releases?per_page=20", headers={"Accept":"application/vnd.github+json","User-Agent":"neofreebird-source", **({"Authorization":f"Bearer {os.environ['GITHUB_TOKEN']}"} if os.environ.get("GITHUB_TOKEN") else {})})
releases=json.load(urllib.request.urlopen(req))
def versions(kind):
 out=[]
 for r in releases:
  if r.get("draft") or r.get("prerelease"): continue
  v=r["tag_name"].lstrip("v")
  if not v.startswith("7."): continue
  ipa=next((a for a in r["assets"] if kind in a["name"] and a["name"].endswith(".ipa")),None)
  if not ipa: continue
  out.append({"version":v,"buildVersion":"1","date":r["published_at"][:10],"localizedDescription":(r.get("body") or "")[:2000],"downloadURL":ipa["browser_download_url"],"size":ipa["size"],"minOSVersion":"15.0"})
 return out
apps=[]
for name,kind,bundle in [("NeoFreeBird Twitter","Twitter","com.atebits.Tweetie2.twitter"),("NeoFreeBird X","-X_","com.atebits.Tweetie2")]:
 apps.append({"name":name,"bundleIdentifier":bundle,"developerName":"NeoFreeBird","subtitle":"Auto-updated from GitHub releases","localizedDescription":"NeoFreeBird, auto-updated hourly from NeoFreeBird/app GitHub releases.","iconURL":"https://github.com/NeoFreeBird.png","tintColor":"#1D9BF0","versions":versions(kind),"appPermissions":{"entitlements":[],"privacy":{}}})
source={"name":"NeoFreeBird (auto)","identifier":"com.afnas.neofreebird-source","sourceURL":"https://raw.githubusercontent.com/Afnas-shan/neofreebird-source/main/apps.json","apps":apps,"news":[]}
open("apps.json","w").write(json.dumps(source,indent=2))
print([a["versions"][0]["version"] if a["versions"] else None for a in apps])
