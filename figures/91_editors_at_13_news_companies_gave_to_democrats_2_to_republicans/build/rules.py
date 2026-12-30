"""The rules of the count: which employer line is which outlet, which job line is which job, which receiver has which party."""
import re
R=lambda s:re.compile(s,re.I)
# --- outlets. Tested in this order; first hit wins. Networks that also make entertainment need a news word (see NEEDS_NEWS).
OUTLETS=[
 # outlets of the right
 ('Fox News','right',r'\bfox ?news\b|\bfox business|\bfnc\b|fox news'),
 ('Newsmax','right',r'\bnews ?max'),
 ('Breitbart','right',r'breitbart'),
 ('Daily Caller','right',r'daily ?caller'),
 ('Daily Wire','right',r'daily ?wire\b'),
 ('The Blaze','right',r'\bthe ?blaze\b|\bblaze (media|tv)|glenn beck|mercury radio arts'),
 ('One America News','right',r'one america news|\boann?\b|herring networks'),
 ('Washington Times','right',r'washington times'),
 ('Washington Examiner','right',r'washington examiner|weekly standard|clarity media'),
 ('Washington Free Beacon','right',r'free beacon'),
 ('New York Post','right',r'new york post\b|\bn\.? ?y\.? ?post\b|\bnypost'),
 ('National Review','right',r'national review'),
 ('The Federalist','right',r'^(the )?federalist$|federalist media'),
 ('Epoch Times','right',r'epoch times'),
 ('Sinclair','right',r'sinclair (broad|tele|media|news)|^sinclair( inc\.?)?$'),
 ('Salem Media','right',r'\bsalem (media|comm|radio|web)|townhall|red ?state'),
 ('Christian Broadcasting Network','right',r'christian broadcasting|\bcbn\b'),
 ('Human Events, American Spectator, WorldNetDaily and others','right',r'human events|american spectator|world ?net ?daily|\bpj media|western journal(ism)?\b(?! of)|american conservative|commentary magazine|just the news|real america.?s voice|\bnewsbusters|media research center|cnsnews'),
 # the thirteen household names (major), other national magazines, sites and channels (national), city papers and chains (city), openly left magazines (left), public television and radio stations (public)
 ('New York Times','major',r'(new york|n\.? ?y\.?) ?times|\bnytimes|\bnyt\b|^nyt(imes| )'),
 ('Washington Post','major',r'washington post|\bwapo\b|\bwash\.? post'),
 ('Wall Street Journal','major',r'wall st(reet|\.)? journal|\bdow jones\b|\bwsj\b|\bbarron.?s\b(?! ed)'),
 ('Los Angeles Times','major',r'(los angeles|l\.? ?a\.?) times'),
 ('USA Today and Gannett','major',r'usa ?today|\bgannett'),
 ('Associated Press','major',r'associated press\b|^(the )?a\.?p\.?$'),
 ('Reuters','major',r'reuters'),
 ('Bloomberg','major',r'\bbloomberg(?! (philanth|school|admin|campaign|for |20))'),
 ('CNN','major',r'\bcnn|cable news network'),
 ('NBC, MSNBC and CNBC','major',r'\bms ?nbc|\bcnbc|\bnbc|ms ?now\b'),
 ('ABC','major',r'\babc\b|\babc ?news|american broadcasting co'),
 ('CBS','major',r'\bcbs'),
 ('NPR','major',r'\bnpr\b|national public radio'),
 ('PBS and public stations','public',r'\bpbs\b|public broadcasting|\bw?net/?thirteen|\bwgbh|\bweta\b(?! (dig|work|fx))|\bkqed|\bwnyc|new york public radio|macneil|newshour|\bwbur\b|\bwttw|\bkcet|\bkpbs|minnesota public radio|american public media|chicago public media|\bwbez\b|\bwhyy\b|\bwamu\b|\bkpcc\b|public radio'),
 ('Politico','national',r'\bpolitico\b'),
 ('Axios','national',r'\baxios\b'),
 ('The Hill','national',r'^(the )?hill( newspaper)?$'),
 ('Roll Call and CQ','national',r'\broll call\b|congressional quarterly|\bcq[ -/]roll'),
 ('National Journal','national',r'national journal'),
 ('The Atlantic','national',r'^(the )?atlantic( (monthly|media|magazine|monthly group).*)?$|atlantic media|atlantic monthly'),
 ('The New Yorker','national',r'^(the )?new yorker( mag.*)?$'),
 ('Vanity Fair and Wired','national',r'vanity fair|\bwired mag|^wired$'),
 ('Time','national',r'^time( magazine)?$|\btime magazine'),
 ('Magazine houses (Conde Nast, Time Inc., Hearst Magazines, Meredith)','mags',r'cond[eé] ?nast|\btime,? inc|hearst mag|meredith|dotdash|^hearst$'),
 ('Newsweek','national',r'\bnewsweek'),
 ('U.S. News','national',r'u\.?s\.? news'),
 ('Forbes and Fortune','national',r'^forbes( (media|magazine|inc).*)?$|^fortune( (media|magazine).*)?$'),
 ('The Economist','national',r'^(the )?economist( .*)?$'),
 ('BuzzFeed and HuffPost','national',r'buzz ?feed|huff(ington)? ?post'),
 ('Vox and New York Magazine','national',r'\bvox( media|\.com)?\b|new york mag|\bthe verge\b'),
 ('Slate and Salon','left',r'^slate( (magazine|group|\.com).*)?$|\bslate magazine|^(the )?slate group|^salon(\.com| media.*)?$'),
 ('Vice','national',r'\bvice (media|news)|^vice$'),
 ('Mother Jones, The Nation, New Republic, American Prospect','left',r'mother jones|^(the )?nation( (magazine|company|institute).*)?$|new republic|american prospect|\bthe progressive\b|democracy now|\btruthout|\balternet|in these times|jacobin'),
 ('ProPublica and other nonprofit newsrooms','national',r'pro ?publica|the intercept|first look media|marshall project|texas tribune|calmatters|\bgrist\b|inside climate|center for public integrity|center for investigative reporting|the 19th|\bthe trace\b|chalkbeat|voice of san diego|the guardian|guardian (us|news|media)'),
 ('Univision and Telemundo','national',r'univision|telemundo'),
 ('C-SPAN','national',r'\bc-?span\b'),
 ('Al Jazeera and BBC','national',r'al jazeera|\bbbc\b|british broadcasting'),
 ('Voice of America and Radio Free Europe','national',r'voice of america|radio free|agency for global media|broadcasting board of gov'),
 ('Newsday','city',r'\bnewsday\b'),
 ('Chicago Tribune and Tribune papers','city',r'chicago tribune|tribune (co\b|company|publishing|media|newspap|content|broad)|\btronc\b|baltimore sun|orlando sentinel|sun[- ]sentinel|hartford courant|daily press\b'),
 ('Boston Globe','city',r'boston globe|^globe newspaper'),
 ('New York Daily News','city',r'(new york|n\.? ?y\.?) daily news'),
 ('Philadelphia Inquirer','city',r'philadelphia (inquirer|daily news|media)|^(the )?inquirer$'),
 ('Hearst papers','city',r'hearst (news|comm|tele)|san francisco chron|houston chron|s\.?f\.? chron'),
 ('McClatchy and Knight Ridder','city',r'mcclatchy|knight ?-?ridder|miami herald|sacramento bee|kansas city star|charlotte observer|star-telegram'),
 ('MediaNews, Lee, Scripps, Advance, Nexstar, Tegna, Gray','city',r'media ?news group|digital first media|\blee enterprises|scripps|advance (publications|local|media|digital)|nexstar|\btegna|\bgray tele|denver post|mercury news|star[- ]ledger|plain dealer|\boregonian|times[- ]picayune|post[- ]dispatch|\bmlive\b|al\.com'),
]
OUTLETS=[(a,b,R(c)) for a,b,c in OUTLETS]
# any other paper, news site or station: the name itself must sound like one
OTHER=R(r'news ?paper|\bnews\b|\bgazette\b|\btribune\b|\bherald\b|\bchronicle\b|\binquirer\b|\bsentinel\b|\bcourier\b|\bdispatch\b|\bobserver\b|\bexaminer\b|\btimes\b|\bdaily\b|\bstar[- ]tribune|\bpost[- ]gazette|\bregister\b|\bdemocrat[- ]gazette|\bplain dealer|\bglobe\b|\bjournal[- ](const|sentinel|news|register)|\bbroadcasting\b|\b[wk][a-z]{2,3}[- ]?(tv|fm|am|radio)\b|television station|tv station|\bpublic media\b')
OTHER_NOT=R(r'newsletter|times square|new times|times (mirror )?real|daily bread|register of|cash register|full time|newswire services|register\w|news ?corp|journal of|globe (life|university|theat)|star tribune found|self|free ?lance|retired|unemploy|\bnone\b|old globe|shakes|theat|law bulletin|court|music|film|productions?\b|entertain|publishers clearing|university|school|college|court|scientific|medical|news america market|animal|daily show')
# networks with large entertainment arms: "ABC, producer" may be a soap opera
NEEDS_NEWS={'ABC','CBS','NBC, MSNBC and CNBC'}   # and Thomson Reuters, whose editors are mostly at its law and tax books
NEWSNET=R(r'news|ms ?nbc|cnbc|ms ?now|60 minutes|today show|radio|now\b')
CALL=re.compile(r'\b[WK][A-Z]{2,3}\b'); CALLNOT={'WALT','WILL','WITH','WEST','WHO','WAS','KIDS','KEY','KIM','WGA','WRI','WORK','WEB'}
def newsnet(e): return bool(NEWSNET.search(e)) or any(x not in CALLNOT for x in CALL.findall(e))
NEWSJOB=R(r'news|journalis|report(er|ing)|correspond')
ENTERT=R(r'\babc[- ]?(studio|family|entertain|signature|daytime|/?disney)|\bcbs[- ]?(studio|television studio|tv studio|entertain|films?|paramount|productions?|sports|interactive|television dist|records?)|\bcbs/para|\bnbc[- ]?(entertain|studio|sports|universal television|productions?)|\babc (supply|home|carpet|fine|liquor|store|bus|nurs|legal|phon|child|learn|elem|bak|auto|plumb|heat|const|rental|unified)|bloomberg (tradebook|phil)|bloomberg,? llp|sports|\bespn|records\b')
# --- jobs
NOTNEWS=R(r'court[- ]*report|court rpt|report(er|ing) service|film|movie|motion pic|theat|music|record(ing)? prod|insurance|\boil\b|\bgas\b|cotton|pork|milk|dairy|livestock|cattle|beef|\bag(ri|\b)|farm|\begg\b|\bcorn\b|expedit|book editor|acquisition|medical editor|technical (editor|writ)|legal|attorney|lawyer|sound editor|event|concert|game|commercial|retired|\bfmr\b|former|creditor|auditor|advertis|sales|court|marketing|sports? prod|soap')
JOBS=[('reporter',R(r'\breport(er|ers)\b|\breporter|journalis[tm]|jounalist|journlist|correspond[ea]nt|\bcolumnist|\bnews ?(anchor|caster)|\banchor(man|woman|person)?\b|bureau chief|newsm[ae]n|newswoman')),
      ('editor',R(r'editor(?!ial)|editorial (page|writer|director|board|prod|editor)|\bcopy ?desk')),
      ('producer',R(r'producer'))]
STRICT=R(r'report(er|ers)\b|editor|producer|correspond[ea]nt|journalist')   # the five words of the order
PICTURE=R(r'video|photo|graphic|design|film|production|tv editor|television editor|puzzle|\blog |promo|social|tape')   # editors who cut or lay out, not editors of words
def norm(s): return re.sub(r'\s+',' ',(s or '').replace('*',' ').strip().upper())
def outlet(emp,occ):
    e=norm(emp)
    if not e: return None
    if re.search(r'\bSELF\b|SELF-|FREE ?LANCE|RETIRED|FORMER|\bRET\b|SCHOOL NEWS|PBS ENGINEER|GERMAN PUBLIC|I HATE THEM|GANNETT (HEALTH|BLOG|FLEM)|GANNETTFLEM|BBC STUDIOS|TURNER BROAD',e) : return None
    for name,side,rx in OUTLETS:
        if rx.search(e):
            if name in NEEDS_NEWS:
                if ENTERT.search(e): return None
                if not (newsnet(e) or NEWSJOB.search(occ or '')): return None
            elif name=='Reuters':
                if re.search('THOM|THORN',e) and not NEWSJOB.search(occ or ''): return None
            elif ENTERT.search(e) and name!='Bloomberg' : return None
            if name=='Bloomberg' and re.search(r'BLOOMBERG,? LLP|TRADEBOOK|PHILAN',e): return None
            return name,side
    if OTHER.search(e) and not OTHER_NOT.search(e): return 'Other papers and stations','local'
    return None
def job(occ):
    o=norm(occ)
    if not o or NOTNEWS.search(o): return None
    for n,rx in JOBS:
        if rx.search(o): return 'picture editor' if n=='editor' and PICTURE.search(o) else n
    return None
