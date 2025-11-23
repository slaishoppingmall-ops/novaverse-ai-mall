SOURCES = {
"ALIEXPRESS": {
"program": "partnerize",
"template": "https://prf.hn/click/camref:{ref}/destination:{url}",
"ref": "YOUR_REF_CODE"
},
"SHEIN": {
"program": "impact",
"template": "https://shein.sjv.io/c/{partner}/{campaign}/{ad}?u={url}",
"partner": "XXXX", "campaign": "YYYY", "ad": "ZZZZ"
}
}

def make_affiliate_url(source: str, url: str) -> str:
cfg = SOURCES[source]
t = cfg["template"]
return (
t.replace("{url}", url)
.replace("{ref}", cfg.get("ref",""))
.replace("{partner}", cfg.get("partner",""))
.replace("{campaign}", cfg.get("campaign",""))
.replace("{ad}", cfg.get("ad",""))
)
