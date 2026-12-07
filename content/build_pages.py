"""Render the travel directory from public GIGM navigation and terminal listings."""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEST = ROOT / 'dist'
GIGM = 'https://gigm.com/'
PLAY = 'https://play.google.com/store/apps/details?id=com.gigm'
APPLE = 'https://apps.apple.com/ng/app/gig-mobility/id1154045195'
TERMINALS = [line.partition('|')[::2] for line in (ROOT/'content/terminals.txt').read_text().splitlines()]
pages = {}
def add(slug, group, title, subtitle, image, body):
    pages[slug] = (group,title,subtitle,image,body)
def link(url, label, primary=False):
    return f'<a class="{"deskButton" if primary else "deskLink"}" href="{escape(url,quote=True)}">{escape(label)}</a>'
def steps(*items):
    return '<ol class="steps">'+''.join(f'<li>{escape(item)}</li>' for item in items)+'</ol>'
def block(heading, content):
    return f'<section class="deskBlock"><h2>{heading}</h2>{content}</section>'
def details(question,answer):
    return f'<details><summary>{escape(question)}</summary><p>{escape(answer)}</p></details>'
def field(label,control):
    return f'<label>{label}{control}</label>'
def select(label,options):
    return field(label,'<select>'+''.join(f'<option>{escape(v)}</option>' for v in options)+'</select>')
def locations(flight=False, charter=False):
    names=('Departure airport','Arrival airport') if flight else ('Pickup location','Destination') if charter else ('Departure terminal','Arrival terminal')
    listing='' if charter else ' list="places"'
    data=['Lagos (LOS)','Abuja (ABV)','London (LHR)','Doha (DOH)','Kigali (KGL)'] if flight else [r[0] for r in TERMINALS]
    return ''.join(field(n,f'<input required maxlength="90" name="{key}"{listing} placeholder="City or {("airport" if flight else "location")}">') for n,key in zip(names,['origin','destination']))+('' if charter else '<datalist id="places">'+''.join(f'<option value="{escape(v)}"></option>' for v in data)+'</datalist>')
def planner(kind):
    trip='' if kind=='prices' else field('Trip type','<select name="trip"><option>One way</option><option>Return</option></select>')
    dates=field('Departure date','<input required type="date" name="depart">')
    if trip: dates+='<label hidden id="returnLabel">Return date<input type="date" name="returnDate"></label>'
    passengers=''
    if kind in ('bus','flight'):
        for label,n in [('Adults','1'),('Children','0')]+([('Infants under 2','0')] if kind=='flight' else []):
            passengers+=field(label,f'<input type="number" required step="1" min="{n}" value="{n}">')
    if kind=='flight': passengers+=select('Cabin preference',['Economy','Premium economy','Business','First'])
    return block('Plan your journey','<form id="planner"><div class="fields">'+trip+locations(kind=='flight',kind=='hire')+dates+passengers+'</div><button class="deskButton">Review trip details</button><output aria-live="polite"></output></form><p class="fine">Keep this plan handy. Enter your details again on GIGM to see current availability and prices.</p>')
def official(path,label):
    return link(path if path.startswith('https:') else GIGM+path,label,True)
def guides(items,url,label):
    return block('How it works',steps(*items)+official(url,label))
travel='Book & explore'
manage='Manage a trip'
company='About GIGM'
add('bus',travel,'Book a bus seat','Travel between terminals. Start with two places and your departure date.','terminal.webp',planner('bus')+guides(['Choose your trip type, terminals, date and passenger counts.','Search departures and select an available seat for your service.','Enter passenger details and complete payment on GIGM. Keep your booking reference.'],'','Find departures on GIGM')+link('index.html#cabin','Try the concept seat map'))
add('flights',travel,'Book a flight','Choose airports, travel dates and a cabin preference before comparing fares.','clouds.webp',planner('flight')+guides(['On Book a Flight, type at least three characters to find each airport.','Set trip type, cabin class, adults, children and infants. Search flights.','Compare the fare conditions, confirm passenger details and pay on the official service.'],'book-a-flight','Search flights on GIGM'))
add('charter',travel,'Hire a bus','Arrange a bus for your group, starting with the pickup point and destination.','terminal.webp',planner('hire')+guides(['Open Hire a Bus and set your trip type and departure date.','Enter the pickup city or location and your destination.','Search on GIGM for matching hire options. Confirm vehicle capacity and the total there.'],'?tab=hire-bus','Open GIGM bus hire'))
add('hirex',travel,'Hire a car with a driver','Book an hourly hire, daily hire or a one-way drop-off through hireX.','road.webp',block('Choose a hire',details('Hourly','Choose one to six hours. Your driver stays with you between stops during the hire.')+details('Daily','Choose daily hire when you need more than six hours.')+details('Drop-off','Choose this for a transfer to a single destination.'))+guides(['Select a hire type, time and pickup details.','Review the available vehicles and features.','Confirm your choice and payment with hireX.'],'https://hirex.gigm.com/','Browse hireX vehicles'))
add('tours',travel,'PASS by GIGM','Explore curated group trips, from Lagos and Abuja to Kenya, Rwanda and Singapore.','clouds.webp',guides(['Search for a destination or choose a country in the PASS catalogue.','Open a tour to see its dates, itinerary, inclusions and per-person price.','Use the tour’s own booking or enquiry option to confirm places with PASS.'],'https://passbygigm.com/','Explore PASS tours')+block('Tour enquiries',link('mailto:inquiries@passbygigm.com','inquiries@passbygigm.com')+link('tel:+2349046367511','0904 636 7511')))
add('water',travel,'Boat hire','GIGM lists boat hire as coming soon to its mobile apps.','water.webp',block('Follow the launch','<p>GIGM currently directs travellers to its app stores for this service. Check the official app for launch updates.</p>'+link(APPLE,'GIG Mobility for iPhone',True)+link(PLAY,'GIG Mobility for Android'))+link('index.html#water','View the lagoon scene'))
add('prices',manage,'Check route prices','Look up a road fare by departure terminal, destination and date.','terminal.webp',planner('prices')+guides(['Choose the two terminals. Use Swap terminals on GIGM to check the other direction.','Select your departure date and search routes.','Review the price and operator for the departure you want.'],'check-route-prices','Compare current route prices'))
add('status',manage,'Booking status','Look up an existing reservation using the reference issued for your trip.','seat-cabin.webp',guides(['Find the booking reference in your confirmation.','Open the GIGM homepage and choose Booking Status.','Enter the reference number and select Check Status.'],'','Open GIGM booking lookup')+block('Need to change the trip?','<p>For date or route changes, contact GIGM before the proposed travel date. Changes depend on availability and may involve fees or a fare difference.</p>'+link('contact.html','Contact support')+link('terms.html','Review ticket conditions')))
def entry(name,address):
    return '<article class="station"><h3>'+escape(name)+'</h3><p>'+escape(address or 'Ask GIGM to confirm the boarding point.')+'</p></article>'
add('terminals',manage,'Find a terminal','Search the 100 listings in GIGM’s public directory, including campuses and special departures.','terminal.webp',block('Terminal directory','<p>Confirm your departure point against your ticket. Special-service names reflect directory labels and do not confirm a current fare or departure.</p><label class="searchField">Search by name, city or address<input id="terminalSearch" type="search" placeholder="Try Jibowu or Abuja"></label><p id="matches" aria-live="polite">100 listings</p><div class="stations">'+''.join(entry(n,a) for n,a in sorted(TERMINALS))+'</div>'+official('bus-terminals','Open GIGM’s live directory and maps')))
add('account',manage,'Your travel account','Choose how you want to continue on GIGM.','window.webp',block('Account options',details('Sign in','Use your existing GIGM account to manage your bookings.')+details('Sign up','Create a travel profile on GIGM for booking management and personalised offers.')+details('Book as a guest','Select Continue without an account on the official entry screen.')+official('registration/entry','Continue to GIGM')))
add('help',manage,'Traveller questions','Quick answers on booking, payments, buses and tickets.','seat-cabin.webp',block('Before you book',details('Can I look up a fare before buying?','Yes. Use Check Route Prices with the origin, destination and departure date.')+details('Where do I select a seat?','Choose a departure through Book a Seat, then use the available seat layout for that service.')+link('prices.html','Check route prices'))+block('After booking',details('How do I check my ticket?','Use the booking reference from your confirmation in Booking Status on the GIGM homepage.')+details('Can I change my road trip?','Contact GIGM with the revised itinerary. Space, change fees and any fare difference apply.')+details('What if I left something on the bus?','Contact GIGM or the terminal promptly with the route, date, seat and a description of the item.')+official('faqs','Read all GIGM FAQs')))
add('about',company,'About GIG Mobility','GIGM connects travellers across Nigeria and Ghana through a terminal network and digital booking services.','terminal.webp',block('The network','<p>GIGM describes a network of more than 40 terminals and over 100 travel routes. Travellers can arrange intercity journeys, flights, tours and private hires through its services.</p>'+link('terminals.html','Explore the terminal directory'))+block('Leadership','<p>GIGM lists Enahoro Okhae as Chief Executive Officer, Kenneth Nwaganga as Chief Technology Officer and Jude Odum as Chief Operations Officer.</p>'+official('about','Meet the full GIGM team')))
add('contact',company,'Contact GIGM','Choose the team that handles your journey.','road.webp',block('Passenger support','<p>20 Ikorodu Express Road, Jibowu, Lagos. GIGM lists 24-hour support.</p>'+link('tel:+2348139851110','0813 985 1110')+link('mailto:contact@gigm.com','contact@gigm.com'))+block('hireX',link('tel:+2348139851110','0813 985 1110')+link('mailto:hireX@thegiggroupng.com','hireX@thegiggroupng.com'))+block('PASS tours',link('tel:+2349046367511','0904 636 7511')+link('mailto:inquiries@passbygigm.com','inquiries@passbygigm.com'))+official('contact-us','Official contacts'))
add('updates',company,'What’s new','Explore changes to GIGM’s booking experience and terminal network.','terminal.webp',block('Product updates','<p>GIGM highlights its dashboard, booking system, trip history, terminal layouts and enterprise partner programme.</p>'+link('account.html','Manage bookings')+link('partners.html','Explore partnerships')+official('what-is-new','Read GIGM’s latest updates')))
add('partners',company,'Enterprise partners','Choose the partnership route that fits how you operate.','road.webp',block('Partnership options',details('Individual partner','For a vehicle owner who wants to drive as a captain within GIGM.')+details('Corporate partner','For a business owner who wants to put vehicles to work on the GIGM platform.')+official('enterprise-partner/1','Start official partner onboarding')))
add('terms',company,'Travel conditions','Review the rules for your journey before paying.','window.webp',block('Road journeys','<p>GIGM publishes rules for check-in, luggage, child fares, missed departures, ticket changes and refunds. Road check-in closes 30 minutes before the estimated departure.</p>')+block('Flights and tours','<p>Airline and supplier fare rules govern changes, refunds and baggage. Review the conditions attached to your chosen fare before paying.</p>'+official('terms-and-conditions','Read the full GIGM terms')))
add('privacy',company,'Privacy policy','Find GIGM’s official explanation of payment handling, location access and data retention.','window.webp',block('Your information','<p>The trip planner in this concept displays your entries in this page. GIGM’s published notice explains how its own website and apps handle information, including location permissions and third-party payment services.</p>'+official('privacy-policy','Read GIGM’s privacy policy')))
add('app',manage,'The GIGM mobile app','Organise your travel and manage bookings on your phone.','road.webp',block('Download the official app',link(PLAY,'Get it on Google Play',True)+link(APPLE,'Download on the App Store'))+block('On the go','<p>Use the app to manage a trip or request a change. Boat hire is listed as an upcoming mobile service.</p>'))
def directory():
    return '<div class="deskGroups">'+''.join('<section><h3>'+g+'</h3>'+''.join(link(s+'.html',t) for s,(group,t,*_) in pages.items() if group==g)+'</section>' for g in [travel,manage,company])+'</div>'
footer='<footer><span>Independent concept by Apex Sync</span>'+link('directory.html','All travel services')+link('contact.html','Contact')+link('terms.html','Terms')+link('privacy.html','Privacy')+'</footer>'
def render(slug,title,group,sub,img,body):
    portrait = img if img == "seat-cabin.webp" else img.replace(".webp", "-portrait.webp")
    html=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)} | GIGM Departure Studio</title><link rel="stylesheet" href="style.css"><link rel="stylesheet" href="desk.css"></head><body class="desk"><header class="deskHeader"><a class="brand" href="index.html" aria-label="GIG Mobility concept home"><img src="gigm-wordmark.svg" alt="GIGM"></a><nav aria-label="Travel desk">{link('directory.html','Travel desk')}{link('status.html','My booking')}</nav></header><main><div class="deskHero" style="--photo:url('{img}');--portrait-photo:url('{portrait}')"><small>{escape(group)}</small><h1>{escape(title)}</h1><p>{escape(sub)}</p></div><div class="deskContent">{body}</div></main>{footer}<script src="desk.js" defer></script></body></html>'''
    (DEST/(slug+'.html')).write_text(html)
for slug,(group,title,sub,img,body) in pages.items():
    render(slug,title,group,sub,img,body)
render('directory','Travel desk','GIG MOBILITY','Book a journey, manage an existing trip or find the team you need.','terminal.webp',directory())
