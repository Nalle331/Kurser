# -*- coding: utf-8 -*-
"""Hämtar amerikanska aktiekurser från Finnhub och sparar dem i kurser.json (körs av GitHub Actions)."""
import json, os, time, datetime, urllib.request, urllib.parse

KEY = os.environ["FINNHUB_KEY"]
US = json.loads(r"""[["APPLE (US)", "AAPL"], ["MICROSOFT (US)", "MSFT"], ["NVIDIA (US)", "NVDA"], ["AMAZON (US)", "AMZN"], ["ALPHABET (US)", "GOOGL"], ["META (US)", "META"], ["TESLA (US)", "TSLA"], ["BROADCOM (US)", "AVGO"], ["NETFLIX (US)", "NFLX"], ["AMD (US)", "AMD"], ["COSTCO (US)", "COST"], ["PALANTIR (US)", "PLTR"], ["ADOBE (US)", "ADBE"], ["CISCO (US)", "CSCO"], ["INTEL (US)", "INTC"], ["QUALCOMM (US)", "QCOM"], ["TEXAS INSTRUMENTS (US)", "TXN"], ["PEPSICO (US)", "PEP"], ["COMCAST (US)", "CMCSA"], ["AMGEN (US)", "AMGN"], ["HONEYWELL (US)", "HON"], ["STARBUCKS (US)", "SBUX"], ["INTUIT (US)", "INTU"], ["BOOKING (US)", "BKNG"], ["GILEAD (US)", "GILD"], ["MICRON (US)", "MU"], ["APPLIED MATERIALS (US)", "AMAT"], ["LAM RESEARCH (US)", "LRCX"], ["ASML (US)", "ASML"], ["PAYPAL (US)", "PYPL"], ["AIRBNB (US)", "ABNB"], ["UBER (US)", "UBER"], ["SHOPIFY (US)", "SHOP"], ["SNOWFLAKE (US)", "SNOW"], ["CROWDSTRIKE (US)", "CRWD"], ["PALO ALTO (US)", "PANW"], ["MODERNA (US)", "MRNA"], ["MONDELEZ (US)", "MDLZ"], ["MARRIOTT (US)", "MAR"], ["ORACLE (US)", "ORCL"], ["SALESFORCE (US)", "CRM"], ["IBM (US)", "IBM"], ["JPMORGAN (US)", "JPM"], ["BANK OF AMERICA (US)", "BAC"], ["WELLS FARGO (US)", "WFC"], ["GOLDMAN SACHS (US)", "GS"], ["MORGAN STANLEY (US)", "MS"], ["CITIGROUP (US)", "C"], ["VISA (US)", "V"], ["MASTERCARD (US)", "MA"], ["AMERICAN EXPRESS (US)", "AXP"], ["BERKSHIRE HATHAWAY (US)", "BRK.B"], ["BLACKROCK (US)", "BLK"], ["JOHNSON & JOHNSON (US)", "JNJ"], ["PFIZER (US)", "PFE"], ["MERCK (US)", "MRK"], ["ABBVIE (US)", "ABBV"], ["ELI LILLY (US)", "LLY"], ["UNITEDHEALTH (US)", "UNH"], ["ABBOTT (US)", "ABT"], ["THERMO FISHER (US)", "TMO"], ["NOVO NORDISK (US)", "NVO"], ["EXXON MOBIL (US)", "XOM"], ["CHEVRON (US)", "CVX"], ["CONOCOPHILLIPS (US)", "COP"], ["COCA-COLA (US)", "KO"], ["PROCTER & GAMBLE (US)", "PG"], ["WALMART (US)", "WMT"], ["HOME DEPOT (US)", "HD"], ["MCDONALDS (US)", "MCD"], ["NIKE (US)", "NKE"], ["DISNEY (US)", "DIS"], ["TARGET (US)", "TGT"], ["LOWES (US)", "LOW"], ["BOEING (US)", "BA"], ["LOCKHEED MARTIN (US)", "LMT"], ["RTX (US)", "RTX"], ["CATERPILLAR (US)", "CAT"], ["DEERE (US)", "DE"], ["GENERAL ELECTRIC (US)", "GE"], ["3M (US)", "MMM"], ["UPS (US)", "UPS"], ["FEDEX (US)", "FDX"], ["FORD (US)", "F"], ["GENERAL MOTORS (US)", "GM"], ["VERIZON (US)", "VZ"], ["AT&T (US)", "T"], ["T-MOBILE (US)", "TMUS"], ["COINBASE (US)", "COIN"], ["ROBINHOOD (US)", "HOOD"], ["SERVICENOW (US)", "NOW"], ["ARM (US)", "ARM"], ["TSMC (US)", "TSM"], ["SPOTIFY (US)", "SPOT"], ["ZOOM (US)", "ZM"], ["SQUARE (BLOCK) (US)", "XYZ"], ["ROBLOX (US)", "RBLX"], ["SUPER MICRO (US)", "SMCI"], ["DELL (US)", "DELL"], ["LINDE (US)", "LIN"], ["NEXTERA (US)", "NEE"], ["AFFIRM (US)", "AFRM"], ["AKAMAI (US)", "AKAM"], ["ALCOA (US)", "AA"], ["ALLY FINANCIAL (US)", "ALLY"], ["AMC ENTERTAINMENT (US)", "AMC"], ["AMERICAN AIRLINES (US)", "AAL"], ["ANALOG DEVICES (US)", "ADI"], ["APPLOVIN (US)", "APP"], ["ARCHER DANIELS (US)", "ADM"], ["ASTRA SPACE (US)", "ASTR"], ["AUTODESK (US)", "ADSK"], ["AUTOMATIC DATA (US)", "ADP"], ["BEYOND MEAT (US)", "BYND"], ["BIOGEN (US)", "BIIB"], ["BLOCK (US)", "XYZ"], ["BRISTOL MYERS (US)", "BMY"], ["CADENCE (US)", "CDNS"], ["CARNIVAL (US)", "CCL"], ["CHEWY (US)", "CHWY"], ["CHIPOTLE (US)", "CMG"], ["CLOUDFLARE (US)", "NET"], ["COGNIZANT (US)", "CTSH"], ["COLGATE (US)", "CL"], ["COUPANG (US)", "CPNG"], ["CVS (US)", "CVS"], ["DATADOG (US)", "DDOG"], ["DELTA AIR LINES (US)", "DAL"], ["DEVON ENERGY (US)", "DVN"], ["DOCUSIGN (US)", "DOCU"], ["DOORDASH (US)", "DASH"], ["DRAFTKINGS (US)", "DKNG"], ["DUPONT (US)", "DD"], ["EBAY (US)", "EBAY"], ["ELECTRONIC ARTS (US)", "EA"], ["ENPHASE (US)", "ENPH"], ["ETSY (US)", "ETSY"], ["EXPEDIA (US)", "EXPE"], ["FIRST SOLAR (US)", "FSLR"], ["FORTINET (US)", "FTNT"], ["FREEPORT-MCMORAN (US)", "FCX"], ["GAMESTOP (US)", "GME"], ["GLOBALFOUNDRIES (US)", "GFS"], ["GODADDY (US)", "GDDY"], ["GOPRO (US)", "GPRO"], ["HASBRO (US)", "HAS"], ["HEWLETT PACKARD (US)", "HPE"], ["HP (US)", "HPQ"], ["HUMANA (US)", "HUM"], ["INTUITIVE SURGICAL (US)", "ISRG"], ["JD.COM (US)", "JD"], ["JETBLUE (US)", "JBLU"], ["KELLOGG (US)", "K"], ["KKR (US)", "KKR"], ["KRAFT HEINZ (US)", "KHC"], ["LUCID (US)", "LCID"], ["LULULEMON (US)", "LULU"], ["LYFT (US)", "LYFT"], ["MARATHON DIGITAL (US)", "MARA"], ["MATCH GROUP (US)", "MTCH"], ["MEDTRONIC (US)", "MDT"], ["MERCADOLIBRE (US)", "MELI"], ["MICROSTRATEGY (US)", "MSTR"], ["NEWMONT (US)", "NEM"], ["NIO (US)", "NIO"], ["NORFOLK SOUTHERN (US)", "NSC"], ["NUCOR (US)", "NUE"], ["OKTA (US)", "OKTA"], ["ON SEMICONDUCTOR (US)", "ON"], ["OPENDOOR (US)", "OPEN"], ["PELOTON (US)", "PTON"], ["PINTEREST (US)", "PINS"], ["PLUG POWER (US)", "PLUG"], ["PURE STORAGE (US)", "PSTG"], ["QUANTUMSCAPE (US)", "QS"], ["REDDIT (US)", "RDDT"], ["REGENERON (US)", "REGN"], ["RIVIAN (US)", "RIVN"], ["ROKU (US)", "ROKU"], ["ROSS STORES (US)", "ROST"], ["SEAGATE (US)", "STX"], ["SIRIUS XM (US)", "SIRI"], ["SKYWORKS (US)", "SWKS"], ["SNAP (US)", "SNAP"], ["SOFI (US)", "SOFI"], ["SOUTHWEST AIRLINES (US)", "LUV"], ["SPLUNK (US)", "SPLK"], ["STELLANTIS (US)", "STLA"], ["SYNOPSYS (US)", "SNPS"], ["TEMPUS AI (US)", "TEM"], ["TRADE DESK (US)", "TTD"], ["TWILIO (US)", "TWLO"], ["UNITY (US)", "U"], ["UNION PACIFIC (US)", "UNP"], ["UPSTART (US)", "UPST"], ["US STEEL (US)", "X"], ["VERTEX (US)", "VRTX"], ["VIATRIS (US)", "VTRS"], ["WARNER BROS DISCOVERY (US)", "WBD"], ["WAYFAIR (US)", "W"], ["WESTERN DIGITAL (US)", "WDC"], ["WORKDAY (US)", "WDAY"], ["ZILLOW (US)", "Z"], ["ZSCALER (US)", "ZS"], ["IONQ (US)", "IONQ"], ["RIGETTI (US)", "RGTI"], ["SOUNDHOUND (US)", "SOUN"], ["RICHTECH (US)", "RR"], ["NUSCALE (US)", "SMR"], ["OKLO (US)", "OKLO"], ["RKLB ROCKET LAB (US)", "RKLB"], ["JOBY AVIATION (US)", "JOBY"], ["HIMS & HERS (US)", "HIMS"], ["CELSIUS (US)", "CELH"], ["DUOLINGO (US)", "DUOL"], ["CARVANA (US)", "CVNA"], ["BLINK CHARGING (US)", "BLNK"], ["NOVAVAX (US)", "NVAX"]]""")
UT = "kurser.json"

def get(url, tries=3):
    err = None
    for _ in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=20) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception as e:
            err = e
            time.sleep(2)
    raise err

data = {"prices": {}, "rate": None}
if os.path.exists(UT):
    try:
        data = json.load(open(UT, encoding="utf-8"))
    except Exception:
        pass
try:
    data["rate"] = float(get("https://api.frankfurter.app/latest?from=USD&to=SEK")["rates"]["SEK"])
except Exception as e:
    print("Dollarkurs fel:", e)
rate = data.get("rate")
now = datetime.datetime.now(datetime.timezone.utc)
data["d"] = now.strftime("%Y-%m-%d %H:%M UTC")
ok = fel = 0
for namn, sym in US:
    try:
        q = get("https://finnhub.io/api/v1/quote?symbol=%s&token=%s" % (urllib.parse.quote(sym), KEY))
        c = q.get("c") or 0
        if c > 0 and rate:
            t = datetime.datetime.fromtimestamp(q.get("t") or time.time(), datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
            data["prices"][namn] = {"usd": c, "sek": round(c * rate, 2), "t": t}
            ok += 1
        else:
            fel += 1
    except Exception as e:
        fel += 1
        print("Fel", namn, e)
    time.sleep(1.1)
json.dump(data, open(UT, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("Klart: %d kurser, %d utan." % (ok, fel))
