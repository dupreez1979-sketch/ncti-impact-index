-- Venue street addresses + Cowra duplicate cleanup.
-- Adds an address column, exposes it through venue_full, loads the
-- addresses from the venue register, and removes the duplicate 'Cowra' row.
-- Run once in the Supabase SQL editor. Safe to run repeatedly.

alter table venues add column if not exists address text;

-- remove the duplicate (bare 'Cowra' with no address; 'Cowra Civic Centre' remains)
delete from venues where name = 'Cowra' and (address is null or address = '');

update venues set address = $a$16 Market St, Merimbula NSW 2548, Australia$a$ where name = $n$The Twyford$n$;
update venues set address = $a$The Civic Gunnedah, Chandos Street, Gunnedah NSW, Australia$a$ where name = $n$Gunnedah Cultural Precinct /The Civic$n$;
update venues set address = $a$33 Railway St, Rooty Hill NSW 2766, Australia$a$ where name = $n$The Coliseum$n$;
update venues set address = $a$Chatswood Concourse, Victoria Avenue, Chatswood NSW, Australia$a$ where name = $n$The Concourse$n$;
update venues set address = $a$Carriageworks, Wilson Street, Eveleigh NSW, Australia$a$ where name = $n$Carriageworks$n$;
update venues set address = $a$Casula Powerhouse Arts Centre, Powerhouse Road, Casula NSW, Australia$a$ where name = $n$Casula Powerhouse/Liverpool Powerhouse$n$;
update venues set address = $a$Sydney Opera House, Sydney NSW, Australia$a$ where name = $n$Sydney Opera House$n$;
update venues set address = $a$Seymour Centre, Cleveland Street, Chippendale NSW, Australia$a$ where name = $n$Seymour Centre$n$;
update venues set address = $a$Glen Street Theatre, Blackbutts Road, Frenchs Forest NSW, Australia$a$ where name = $n$Glen Street Theatre$n$;
update venues set address = $a$Joan Sutherland Performing Arts Centre, High Street, Penrith NSW, Australia$a$ where name = $n$Joan Sutherland PAC$n$;
update venues set address = $a$The Pavilion Performing Arts Centre Sutherland, Eton Street, Sutherland NSW, Australia$a$ where name = $n$The Pavillion$n$;
update venues set address = $a$Riverside Theatres, Church Street, Parramatta NSW, Australia$a$ where name = $n$Riverside Theatres$n$;
update venues set address = $a$Darling Quarter Theatre, Harbour Street, Sydney NSW, Australia$a$ where name = $n$DQ$n$;
update venues set address = $a$Blue Mountains Theatre And Community Hub, Macquarie Road, Springwood NSW, Australia$a$ where name = $n$Blue Mountains Theatre$n$;
update venues set address = $a$Goulburn Performing Arts Centre, Auburn Street, Goulburn NSW, Australia$a$ where name = $n$Goulburn PAC$n$;
update venues set address = $a$Merrigong Theatre Company, Burelli Street, Wollongong NSW, Australia$a$ where name = $n$IPAC / Merrigong Theatre Co$n$;
update venues set address = $a$Shoalhaven Entertainment Centre, Bridge Road, Nowra NSW, Australia$a$ where name = $n$Shoalhaven Ent Centre$n$;
update venues set address = $a$Wollondilly Performing Arts Centre, Menangle Street, Picton NSW, Australia$a$ where name = $n$Wollondilly PAC$n$;
update venues set address = $a$The Q - Queanbeyan Performing Arts Centre, Crawford Street, Queanbeyan NSW, Australia$a$ where name = $n$Queanbeyan Perf Arts Centre$n$;
update venues set address = $a$Bathurst Memorial Entertainment Centre, William Street, Bathurst NSW, Australia$a$ where name = $n$Bathurst Memorial Ent Centre$n$;
update venues set address = $a$Dubbo Regional Theatre & Convention Centre, Darling Street, Dubbo NSW, Australia$a$ where name = $n$Dubbo Regional Theatre$n$;
update venues set address = $a$Griffith Regional Theatre, Neville Place, Griffith NSW, Australia$a$ where name = $n$Griffith Regional Theatre$n$;
update venues set address = $a$Orange Civic Centre complex, Byng Street, Orange NSW, Australia$a$ where name = $n$Orange Civic Theatre$n$;
update venues set address = $a$Wagga Wagga Civic Theatre, Tarcutta Street, Wagga Wagga NSW, Australia$a$ where name = $n$Wagga Wagga Civic Theatre$n$;
update venues set address = $a$Civic Theatre, Hunter Street, Newcastle NSW, Australia$a$ where name = $n$Newcastle Civic Theatre$n$;
update venues set address = $a$Performance Arts Culture Cessnock, Vincent Street, Cessnock NSW, Australia$a$ where name = $n$Cessnock Community PAC$n$;
update venues set address = $a$Glasshouse, Hay Street, Port Macquarie NSW, Australia$a$ where name = $n$Glasshouse, Port Macquarie$n$;
update venues set address = $a$The Art House, Margaret Street, Wyong NSW, Australia$a$ where name = $n$The Art House$n$;
update venues set address = $a$Jetty Memorial Theatre, Harbour Drive, Coffs Harbour NSW, Australia$a$ where name = $n$Coffs Harbour Jetty Theatre$n$;
update venues set address = $a$Capitol Theatre Tamworth, Peel Street, Tamworth NSW, Australia$a$ where name = $n$Capitol Theatre Tamworth$n$;
update venues set address = $a$Laycock Street Community Theatre, Laycock Street, Wyoming NSW, Australia$a$ where name = $n$Laycock Street Community Theatre$n$;
update venues set address = $a$Manning Entertainment Centre, Manning River Drive, Taree NSW, Australia$a$ where name = $n$Manning Entertainment Centre - Taree$n$;
update venues set address = $a$NORPA, Woodlark Street, Lismore NSW, Australia$a$ where name = $n$NORPA - Lismore$n$;
update venues set address = $a$78 Flushcombe Rd, Blacktown NSW 2148$a$ where name = $n$Blacktown Arts Centre$n$;
update venues set address = $a$Bega Valley Commemorative Civic Centre, Zingel Place, Bega NSW, Australia$a$ where name = $n$Bega Entertainment Centre$n$;
update venues set address = $a$Bondi Pavilion, Queen Elizabeth Drive, Bondi Beach NSW, 2026, Australia$a$ where name = $n$Bondi Pavilion Theatre (and Bondi Festival)$n$;
update venues set address = $a$Broken Hill Civic Centre, Chloride Street, Broken Hill NSW, Australia$a$ where name = $n$Broken Hill Ent Centre$n$;
update venues set address = $a$12 Vesper St, Batemans Bay NSW 2536, Australia$a$ where name = $n$Batemans Bay Bay Pavillions$n$;
update venues set address = $a$Albury Entertainment Centre, Swift Street, Albury NSW, Australia$a$ where name = $n$Albury Entertainment Centre$n$;
update venues set address = $a$Byron Theatre, Jonson Street, Byron Bay NSW, Australia$a$ where name = $n$Byron Theatre$n$;
update venues set address = $a$Cowra Civic Centre, Darling Street, Cowra NSW, Australia$a$ where name = $n$Cowra Civic Centre$n$;
update venues set address = $a$Proserpine Entertainment Centre, Whitsundays, Main Street, Proserpine QLD, Australia$a$ where name = $n$Proserpine Entertainment Centre$n$;
update venues set address = $a$The J Noosa, Noosa Drive, Noosa Heads QLD, Australia$a$ where name = $n$The J Theatre, Sunshine Coast$n$;
update venues set address = $a$Darwin Festival, Festival Park, Harry Chan Avenue, Darwin City NT, Australia$a$ where name = $n$Darwin Festival$n$;
update venues set address = $a$Home Of The Arts (HOTA) Parklands, Ouyan Street, Surfers Paradise QLD, Australia$a$ where name = $n$Home of The Arts (HOTA)$n$;
update venues set address = $a$Paroo Shire Council - Civic and Community Enterprise Centre (CCEC), Stockyard Street, Cunnamulla QLD, Australia$a$ where name = $n$Cunnamulla Civic Centre / Paroo Shire Hall c/o Western Touring Circuit$n$;
update venues set address = $a$Redland Performing Arts Centre, Middle Street, Cleveland QLD, Australia$a$ where name = $n$Redland Performing Arts Centre$n$;
update venues set address = $a$Ipswich Civic Centre, Nicholas Street, Ipswich QLD, Australia$a$ where name = $n$Ipswich Civic Centre$n$;
update venues set address = $a$Logan Entertainment Centre, Wembley Road, Logan Central QLD, Australia$a$ where name = $n$Logan Entertainment Centre$n$;
update venues set address = $a$The Events Centre, Caloundra, Minchinton Street, Caloundra QLD, Australia$a$ where name = $n$The Events Centre Caloundra$n$;
update venues set address = $a$Sunshine Coast Regional Council, First Avenue, Maroochydore QLD, Australia$a$ where name = $n$Sunshine Coast Regional Council$n$;
update venues set address = $a$Queensland Performing Arts Centre, Cultural Precinct Cnr Grey, Melbourne Street, South Brisbane QLD, Australia$a$ where name = $n$Queensland Performing Arts Centre$n$;
update venues set address = $a$QUT Gardens Theatre, George Street, Brisbane City QLD, Australia$a$ where name = $n$QUT Gardens Theatre$n$;
update venues set address = $a$Brisbane Powerhouse, Lamington Street, New Farm QLD, Australia$a$ where name = $n$Brisbane Powerhouse$n$;
update venues set address = $a$57 Bungil St, Roma QLD 4455$a$ where name = $n$Roma Bungil Cultural Centre c/o Western Touring Circuit$n$;
update venues set address = $a$Thomas Dixon Centre, Montague Road, West End QLD, Australia$a$ where name = $n$Thomas Dixon Centre (Queensland Ballet)$n$;
update venues set address = $a$Rose Street, Blackall QLD, Australia$a$ where name = $n$Blackall Cultural Centre c/o Western Touring Circuit$n$;
update venues set address = $a$The Empire, Neil Street, Toowoomba City QLD, Australia$a$ where name = $n$Empire Theatre - Toowoomba$n$;
update venues set address = $a$Longreach Regional Council, Eagle Street, Longreach QLD, Australia$a$ where name = $n$Longreach Civic & Cultural Centre c/o Western Touring Circuit$n$;
update venues set address = $a$Moncrieff Entertainment Centre, Bourbong Street, Bundaberg Central QLD, Australia$a$ where name = $n$Moncrieff Theatre, Bundaberg$n$;
update venues set address = $a$5 Vindex St, Winton, QLD 4735, Australia$a$ where name = $n$Winton Shire Hall c/o Western Touring Circuit$n$;
update venues set address = $a$Gympie Regional Council QLD, Australia$a$ where name = $n$Gympie Regional Council$n$;
update venues set address = $a$Mount Isa Civic Centre, West Street, Mount Isa City QLD, Australia$a$ where name = $n$Mount Isa Civic Centre$n$;
update venues set address = $a$Brolga Theatre and Convention Centre, Walker Street, Maryborough Fraser Coast Regional, QLD, Australia$a$ where name = $n$Brolga Theatre and Convention Centre - Fraser Coast$n$;
update venues set address = $a$Gladstone Entertainment Convention Centre, Goondoon Street, Gladstone Central QLD, Australia$a$ where name = $n$Gladstone Entertainment Centre$n$;
update venues set address = $a$Pilbeam Theatre, Cambridge Street, Rockhampton City QLD, Australia$a$ where name = $n$Pilbeam Theatre - Rockhampton$n$;
update venues set address = $a$Townsville Civic Theatre, Boundary Street, South Townsville QLD, Australia$a$ where name = $n$Townsville Civic Centre$n$;
update venues set address = $a$Cairns Performing Arts Centre, Florence Street, Cairns City QLD, Australia$a$ where name = $n$Cairns Performing Arts Centre$n$;
update venues set address = $a$Burdekin Theatre, Queen Street, Ayr QLD, Australia$a$ where name = $n$Burdekin Theatre, Ayr$n$;
update venues set address = $a$Mackay Entertainment & Convention Centre (MECC), Alfred Street, Mackay QLD, Australia$a$ where name = $n$Mackay Entertainment and Convention Centre$n$;
update venues set address = $a$Dancenorth Australia, Walker Street, Townsville City QLD, Australia$a$ where name = $n$Northern Australia Festival for the Arts (NAFA) Townsville$n$;
update venues set address = $a$Venue 114, Sportsmans Parade, Bokarina QLD, Australia$a$ where name = $n$Venue 114, Sunshine Coast$n$;
update venues set address = $a$Arts Centre Melbourne, Saint Kilda Road, Southbank VIC, Australia$a$ where name = $n$Arts Centre Melbourne$n$;
update venues set address = $a$The National Theatre Melbourne, Carlisle Street, St Kilda VIC, Australia$a$ where name = $n$The National$n$;
update venues set address = $a$Alexander Theatre, Monash University Clayton Campus, Exhibition Walk, Clayton VIC, Australia$a$ where name = $n$The Alexander Theatre, Monash Performing Arts Centres$n$;
update venues set address = $a$Union Theatre, Monash Road, Parkville VIC, Australia$a$ where name = $n$The Union Theatre, Melbourne University$n$;
update venues set address = $a$Athenaeum Theatre, Collins Street, Melbourne VIC, Australia$a$ where name = $n$The Athenaeum Theatre$n$;
update venues set address = $a$Comedy Theatre, Exhibition Street, Melbourne VIC, Australia$a$ where name = $n$The Comedy Theatre$n$;
update venues set address = $a$Clocktower Centre, Mount Alexander Road, Moonee Ponds VIC, Australia$a$ where name = $n$Clocktower Centre$n$;
update venues set address = $a$Bunjil Place, Patrick Northeast Drive, Narre Warren VIC, Australia$a$ where name = $n$Bunjil Place$n$;
update venues set address = $a$The Round, Whitehorse Road, Nunawading VIC, Australia$a$ where name = $n$Whitehorse Performing Arts Centre (The Round)$n$;
update venues set address = $a$Frankston Arts Centre, Davey Street, Frankston VIC, Australia$a$ where name = $n$Frankston Arts Centre$n$;
update venues set address = $a$Karralyka Centre, Mines Road, Ringwood East VIC, Australia$a$ where name = $n$Karralyka Centre$n$;
update venues set address = $a$Geelong Arts Centre, Little Malop Street, Geelong VIC, Australia$a$ where name = $n$Geelong Arts Centre$n$;
update venues set address = $a$979 Nepean Hwy, Moorabbin VIC 3189$a$ where name = $n$Kingston Arts Centre$n$;
update venues set address = $a$Lighthouse Theatre Warrnambool, Timor Street, Warrnambool VIC, Australia$a$ where name = $n$Lighthouse Theatre Warrnambool$n$;
update venues set address = $a$COPACC - Colac Otway Performing Arts & Cultural Centre, Gellibrand Street, Colac VIC, Australia$a$ where name = $n$Colac Otway Performing Arts$n$;
update venues set address = $a$Portland Arts Centre, Glenelg Street, Portland VIC, Australia$a$ where name = $n$Portland Arts Centre$n$;
update venues set address = $a$Wyndham Cultural Centre, Watton Street, Werribee VIC, Australia$a$ where name = $n$Wyndham Cultural Centre$n$;
update venues set address = $a$Hamilton Performing Arts Centre, Brown Street, Hamilton VIC, Australia$a$ where name = $n$Hamilton Performing Arts Centre$n$;
update venues set address = $a$Mildura Arts Centre, Cureton Avenue, Mildura VIC, Australia$a$ where name = $n$Mildura Arts Centre$n$;
update venues set address = $a$Swan Hill Town Hall Performing Arts and Conference Centre, McCallum Street, Swan Hill VIC, Australia$a$ where name = $n$Swan Hill Performing Arts Centre$n$;
update venues set address = $a$Cowes Cultural Centre, Thompson Avenue, Cowes Bass Coast, VIC, Australia$a$ where name = $n$The Union Theatre, Wonthaggi (Bass Coast Cultural Venues)$n$;
update venues set address = $a$Berninneit, Thompson Avenue, Cowes VIC, Australia$a$ where name = $n$Berninneit, Cowes/Phillip Island (Bass Coast Cultural Venues)$n$;
update venues set address = $a$Gippsland Performing Arts Centre, Kay Street, Traralgon VIC, Australia$a$ where name = $n$Gippsland Performing Arts Centre$n$;
update venues set address = $a$The Forge Theatre & Arts Hub, McKean Street, Bairnsdale VIC, Australia$a$ where name = $n$Bairnsdale: The Forge Theatre and Arts Hub$n$;
update venues set address = $a$The Memo Healesville, Maroondah Highway, Healesville VIC, Australia$a$ where name = $n$The Memo (Healesville)$n$;
update venues set address = $a$The Wedge - Performing Arts Centre, Foster Street, Sale VIC, Australia$a$ where name = $n$The Wedge PAC (Sale)$n$;
update venues set address = $a$West Gippsland Arts Centre, Civic Place, Warragul VIC, Australia$a$ where name = $n$West Gippsland Arts Centre$n$;
update venues set address = $a$Her Majesty's Theatre Ballarat, Lydiard Street South, Ballarat Central VIC, Australia$a$ where name = $n$Her Majesty's Theatre, Ballarat$n$;
update venues set address = $a$Riverlinks Eastbank, Welsford Street, Shepparton VIC, Australia$a$ where name = $n$Riverlinks - Shepparton$n$;
update venues set address = $a$The Capital, View Street, Bendigo VIC, Australia$a$ where name = $n$The Capital and/or Ulumbarra - Bendigo$n$;
update venues set address = $a$Wangaratta Performing Arts & Convention Centre, Ford Street, Wangaratta VIC, Australia$a$ where name = $n$Wangaratta Performing Arts Centre$n$;
update venues set address = $a$The Cube Wodonga, Hovell Street, Wodonga VIC, Australia$a$ where name = $n$The Cube Wodonga$n$;
update venues set address = $a$10 Gaol Rd, Bendigo VIC 3550, Australia$a$ where name = $n$Ulumbarra Theatre - Bendigo$n$;
update venues set address = $a$Mandurah Performing Arts Centre, Ormsby Terrace, Mandurah WA, Australia$a$ where name = $n$Mandurah Performing Arts Centre$n$;
update venues set address = $a$Queens Park Theatre, Cathedral Avenue, Geraldton WA, Australia$a$ where name = $n$Queens Park Theatre$n$;
update venues set address = $a$Red Earth Arts Precinct, Welcome Road, Karratha WA, Australia$a$ where name = $n$Red Earth Arts Precinct$n$;
update venues set address = $a$Cummins Theatre, Bates Street, Merredin WA, Australia$a$ where name = $n$Cummins Theatre$n$;
update venues set address = $a$Esperance Civic Centre, Council Place, Esperance WA, Australia$a$ where name = $n$Esperance Civic Centre$n$;
update venues set address = $a$Goldfields Arts Centre, Cheetham Street, Kalgoorlie WA, Australia$a$ where name = $n$Goldfields Arts Centre, Kalgoorlie$n$;
update venues set address = $a$Albany Entertainment Centre, Albany Entertainment Centre, Toll Place, Albany WA, Australia$a$ where name = $n$Albany Entertainment Centre$n$;
update venues set address = $a$Arts Margaret River, Nala Bardip Mia – Margaret River HEART, Wallcliffe Road, Margaret River WA, Australia$a$ where name = $n$Nala Bardip Mia - Margaret River HEART$n$;
update venues set address = $a$Bunbury Regional Entertainment Centre (BREC), Blair Street, Bunbury WA, Australia$a$ where name = $n$Bunbury Regional Ent Centre$n$;
update venues set address = $a$Saltwater Busselton, Queen Street, Busselton WA, Australia$a$ where name = $n$Saltwater Busselton$n$;
update venues set address = $a$Matt Dann Theatre & Cinema, Hamilton Road, South Hedland WA, Australia$a$ where name = $n$Matt Dann Theatre & Cinema$n$;
update venues set address = $a$Moora Community Resource Centre & Visitors Centre, Padbury Street, Moora WA, Australia$a$ where name = $n$Moora Performing Arts Centre$n$;
update venues set address = $a$Koorliny Arts Centre, Hutchins Way, Kwinana Town Centre WA, Australia$a$ where name = $n$Koorliny Arts Centre$n$;
update venues set address = $a$Broome Civic Centre, Weld Street, Broome WA, Australia$a$ where name = $n$Broome Civic Centre$n$;
update venues set address = $a$University Theatres Shed, Stirling Highway, Crawley Perth, WA, Australia$a$ where name = $n$University Theatres$n$;
update venues set address = $a$State Theatre Centre of WA, William Street, Perth WA, Australia$a$ where name = $n$Heath Ledger Theatre$n$;
update venues set address = $a$The Regal Theatre, Hay Street, Subiaco WA, Australia$a$ where name = $n$The Regal$n$;
update venues set address = $a$Canberra Theatre Centre, London Circuit, Canberra ACT, Australia$a$ where name = $n$Canberra Theatre Centre$n$;
update venues set address = $a$Erindale Theatre, McBryde Crescent, Wanniassa ACT, Australia$a$ where name = $n$Erindale Theatre$n$;
update venues set address = $a$137 Reed Street North, Greenway ACT, Australia$a$ where name = $n$Tuggeranong Performing Arts Centre$n$;
update venues set address = $a$The Street Theatre, The Street Theatre, Childers Street, Canberra ACT, Australia$a$ where name = $n$The Street Theatre, Canberra$n$;
update venues set address = $a$Gorman Arts Centre, Gorman Arts Centre, Ainslie Avenue, Braddon ACT, Australia$a$ where name = $n$Gorman House Arts Centre ACT$n$;
update venues set address = $a$Araluen Arts Centre, Larapinta Drive, Araluen NT, Australia$a$ where name = $n$Araluen Arts Centre$n$;
update venues set address = $a$Darwin Entertainment Centre, Mitchell Street, Darwin City NT, Australia$a$ where name = $n$Darwin Entertainment Centre$n$;
update venues set address = $a$Burnie Arts Centre, Wilmot Street, Burnie TAS, Australia$a$ where name = $n$Burnie Arts & Function Centre$n$;
update venues set address = $a$Princess Theatre, Brisbane Street, Launceston TAS, Australia$a$ where name = $n$Theatre North (Princess Theatre) Launceston$n$;
update venues set address = $a$Theatre Royal, Entry via The Hedberg, corner of Campbell &, Collins Street, Hobart TAS, Australia$a$ where name = $n$Theatre Royal, Hobart$n$;
update venues set address = $a$Devonport Entertainment Centre, Rooke Street, Devonport TAS, Australia$a$ where name = $n$Devonport Entertainment  Centre$n$;
update venues set address = $a$Adelaide Festival Centre, King William Road, Adelaide SA, Australia$a$ where name = $n$Dream Big Festival$n$;
update venues set address = $a$Adelaide Festival Centre, King William Road, Adelaide SA, Australia$a$ where name = $n$Adelaide Festival Centre$n$;
update venues set address = $a$Golden Grove Arts Centre, Tenison Place, Golden Grove SA, Australia$a$ where name = $n$Golden Grove Arts Centre$n$;
update venues set address = $a$Marion Cultural Centre, Diagonal Road, Oaklands Park SA, Australia$a$ where name = $n$Marion Cultural Centre$n$;
update venues set address = $a$Barossa Arts Centre, Magnolia Road, Tanunda SA, Australia$a$ where name = $n$Barossa Arts & Convention Centre$n$;
update venues set address = $a$Hopgood Theatre, Ramsay Place, Noarlunga Centre SA, Australia$a$ where name = $n$Hopgood Theatre  (co/ Country Arts SA)$n$;
update venues set address = $a$Northern Festival Centre, Gertrude Street, Port Pirie SA, Australia$a$ where name = $n$Northern Festival Centre (co/ Country Arts SA)$n$;
update venues set address = $a$Chaffey Theatre, Seventeenth Street, Renmark SA, Australia$a$ where name = $n$Chaffey Theatre  (co/ Country Arts SA)$n$;
update venues set address = $a$Middleback Theatre, Nicolson Avenue, Whyalla Norrie SA, Australia$a$ where name = $n$Middleback Theatre  (co/ Country Arts SA)$n$;
update venues set address = $a$Playford Civic Centre, Playford Boulevard, Elizabeth SA, Australia$a$ where name = $n$Playford Civic Centre$n$;
update venues set address = $a$The Arts Centre, Gawler Street, Port Noarlunga SA, Australia$a$ where name = $n$Arts Centre Port Noarlunga$n$;
update venues set address = $a$Nautilus Arts Centre, Tasman Terrace, Port Lincoln SA, Australia$a$ where name = $n$Nautilus Theatre. Port Lincoln$n$;
update venues set address = $a$Lea Memorial Theatre, Hannagan Street, Port Augusta SA, Australia$a$ where name = $n$Lea Memorial Theatre, Port Augusta$n$;
update venues set address = $a$Sir Robert Helpmann Theatre, Watson Terrace, Mount Gambier SA, Australia$a$ where name = $n$Sir Robert Helpmann Theatre  (co/ Country Arts SA)$n$;
update venues set address = $a$Naracoorte Town Hall, Smith Street, Naracoorte SA, Australia$a$ where name = $n$Naracoorte Town Hall$n$;
update venues set address = $a$Civic Centre, George Street, Millicent SA, Australia$a$ where name = $n$Millicent Civic & Arts Centre$n$;
update venues set address = $a$Murray Bridge Performing Arts + Function Centre, Bridge Street, Murray Bridge SA, Australia$a$ where name = $n$Murray Bridge Performing Arts$n$;
update venues set address = $a$72 St Georges Terrace, St George QLD 4487$a$ where name = $n$St George Cultural Centre$n$;
update venues set address = $a$Mary St, Windorah QLD 4481, Australia$a$ where name = $n$Windorah Community Centre c/o Western Touring Circuit$n$;
update venues set address = $a$Quilpie Shire Hall, Brolga Street, Quilpie QLD, Australia$a$ where name = $n$Qiulpie Shire Hall c/o Western Touring Circuit$n$;
update venues set address = $a$Thargomindah Shire Hall, 49 Dowling Street, Thargomindah QLD, 4492, Australia$a$ where name = $n$Thargomindah Shire Hall c/o Western Touring Circuit$n$;
update venues set address = $a$38/42 Daintree St, Cloncurry QLD 4824, Australia$a$ where name = $n$Cloncurry Shire Hall c/o Western Touring Circuit$n$;
update venues set address = $a$Alpha Town Hall, 71 Ash St, Barcaldine, QLD, 4725, Australia$a$ where name = $n$Barcaldine Town Hall c/o Western Touring Circuit$n$;
update venues set address = $a$Tambo Shire Hall, 21 Arthur Street, Tambo QLD, Australia$a$ where name = $n$Tambo Shire Hall c/o Western Touring Circuit$n$;
update venues set address = $a$Charleville Town Hall, Charleville QLD, Australia$a$ where name = $n$Charleville Town Hall c/o Western Touring Circuit$n$;
update venues set address = $a$Jundah Hall, 18 Dickson Street, Jundah QLD, Australia$a$ where name = $n$Jundah Hall c/o Western Touring Circuit$n$;
update venues set address = $a$86 Mosman St, Charters Towers City QLD 4820, Australia$a$ where name = $n$World Theatre -Charters Towers$n$;
update venues set address = $a$Stratford Street, Stonehenge QLD, 4730, Australia$a$ where name = $n$Stonehenge Hall c/o Western Touring Circuit$n$;

-- venue_full now carries the address.
-- The view must be dropped first: replace-in-place cannot insert a column mid-list.
drop view if exists venue_full;
create view venue_full as
select
  v.id, v.name, v.state, v.status, v.postcode, v.address,
  v.sa2_code as sa2code, v.sa3_code as sa3code, v.sa2_name as sa2name,
  json_build_array(v.lat, v.lng) as ll,
  json_build_object(
    'em_pct', v.sa2_em_pct, 'decile', v.sa2_decile, 'ra', v.sa2_ra,
    'em_sub', s.e2, 'seifa_sub', s.d2, 'rem_sub', s.r2,
    'dv2_sub', s.v2, 'dv2_pct', s.vp2,
    'census', (to_jsonb(c2) - 'sa2_code')
  ) as sa2,
  json_build_object(
    'em_pct', v.sa3_em_pct, 'decile', v.sa3_decile, 'ra', v.sa3_ra,
    'em_sub', s.e3, 'seifa_sub', s.d3, 'rem_sub', s.r3,
    'dv2_sub', s.v3, 'dv2_pct', s.vp3,
    'census', (to_jsonb(c3) - 'sa3_code')
  ) as sa3,
  json_build_object('a', json_build_array(v.c2_0_4, v.c2_5_9, v.c2_10_14), 't', v.c2_t) as "childSA2",
  json_build_object('a', json_build_array(v.c3_0_4, v.c3_5_9, v.c3_10_14), 't', v.c3_t) as "childSA3"
from venues v
left join sa2_scores s  on s.sa2_code = v.sa2_code
left join census_sa2 c2 on c2.sa2_code = v.sa2_code
left join census_sa3 c3 on c3.sa3_code = v.sa3_code
where v.active is true;
