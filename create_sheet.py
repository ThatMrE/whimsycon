import json
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials

# Load token
token_path = r"C:\Users\ercre\.openclaw\workspace\gdrive_token.json"
with open(token_path) as f:
    token_data = json.load(f)

creds = Credentials(
    token=token_data['token'],
    refresh_token=token_data['refresh_token'],
    token_uri=token_data['token_uri'],
    client_id=token_data['client_id'],
    client_secret=token_data['client_secret'],
    scopes=token_data['scopes']
)

# Load people data
with open(r"C:\Users\ercre\.openclaw\workspace\whimsycon\people_research.json") as f:
    people = json.load(f)

# Personalized messages for each person
messages = {
    1: "Dear Sister Roma — San Francisco owes you a debt of glitter and gratitude. We're putting together Whimsycon, a weekend gathering at Frontier Tower for the city's wildest and most wonderful organizers of joy. You've been blessing this city in whiteface and habit for 40+ years and we'd love nothing more than to have the Sisters present. Can we tempt you with a weekend of mischief among fellow oddballs? — The Whimsycon Collective",
    2: "Dear Sister Adhanarisvara — You were there on Easter 1979 when three people in nun habits walked down Castro Street and changed San Francisco forever. We're gathering 100 of the city's most whimsical troublemakers at Frontier Tower for Whimsycon. Your presence would honor the founding spirit of chaos-as-service. — The Whimsycon Collective",
    3: "Dear Mark Pauline — Your machines have been destroying things beautifully for nearly 50 years. We are gathering SF's most spectacularly unhinged creators at Frontier Tower for Whimsycon. We cannot promise we'll survive the weekend but we think you'd find the company stimulating. Please bring exactly one small robot. — The Whimsycon Collective",
    4: "Dear Chicken John — From the Odeon to the mayoral race to whatever magnificent chaos you've cooked up most recently, you ARE San Francisco's id. We're gathering 100 of the city's most whimsical troublemakers at Frontier Tower for a weekend festival called Whimsycon. Your presence would be mandatory for the space-time continuum. — The Whimsycon Collective",
    5: "Dear Frank Chu — The 12 Galaxies have been watching. We believe Whimsycon at Frontier Tower may be the very event you've been protesting toward. We cannot promise intergalactic compensation but we can promise a weekend of fellow spectacular minds, big signs welcome. — The Whimsycon Collective",
    6: "Dear Jamie — You bought a nightclub out of spite and love and have been fighting for it for 25 years while documenting everything on your blog. That's art. We're hosting Whimsycon at Frontier Tower — a weekend for SF's professional oddballs — and we'd be honored to have DNA Lounge's unlikely proprietor join us. — The Whimsycon Collective",
    7: "Dear Dave Eggers — You disguised a tutoring center as a pirate supply store because city zoning required retail, and in doing so created a model that spread across the country. We're throwing Whimsycon at Frontier Tower — a gathering for the people who find creative loopholes in reality. Your presence would be splendid. — The Whimsycon Collective",
    8: "Dear Kevin Evans — You helped organize Zone Trip #4 and accidentally invented Burning Man. You co-founded the Cacophony Society and from its chaos sprang SantaCon, the Brides of March, and a thousand acts of public joy. We're throwing Whimsycon at Frontier Tower and we need you there. — The Whimsycon Collective",
    9: "Dear John Law — You co-organized a 'bad day at Black Rock' that became the world's great experiment in radical self-expression. We're gathering SF's finest chaotic minds at Frontier Tower for Whimsycon — and the man who helped birth Burning Man belongs in the room. — The Whimsycon Collective",
    10: "Dear Larry Harvey — Though you're no longer with us, your spirit of radical self-expression lives in every fire lit, every effigy raised, every desert city built and dismantled. We hold Whimsycon in the tradition you helped create. The playa remembers. — The Whimsycon Collective",
    11: "Dear Danger Ranger — You invented the Rangers, a corps of peacekeepers armed only with empathy, and patrolled the most spectacular temporary city on Earth. We're gathering the unusual at Frontier Tower for Whimsycon and your calm, principled weirdness would be an asset. — The Whimsycon Collective",
    12: "Dear Carrie Galbraith — You helped write the book — literally — on SF's Cacophony Society, and before that you co-organized Zone Trip #4 that spawned Burning Man. We're convening the next generation of joyful troublemakers at Frontier Tower for Whimsycon and your presence would be an honor. — The Whimsycon Collective",
    13: "Dear Scott Beale — For 30 years you've shown up with a camera everywhere SF was being weird and made sure the rest of the world could see. We're putting together Whimsycon at Frontier Tower and we want you there — both as an honored participant and, yes, because we'd love you to document it. — The Whimsycon Collective",
    14: "Dear Lawrence Ferlinghetti — You published Howl, went to trial for it, and won. Then kept writing and agitating for another 65 years. Though you've passed, we raise a glass to you every time a San Franciscan says something that needs to be said. Whimsycon is dedicated to your spirit. — The Whimsycon Collective",
    15: "Dear Chris Carlsson — You helped birth a leaderless monthly bike ride that spread to 300 cities and has never had a permit or an official leader. That's organizational genius of the purest kind. We're gathering SF's finest non-hierarchical mischief-makers at Frontier Tower for Whimsycon. Roll in. — The Whimsycon Collective",
    16: "Dear Mitch Altman — You invented a universal remote that only turns televisions OFF and co-founded a hackerspace that runs on 'be excellent to each other.' That is the correct set of priorities. We're hosting Whimsycon at Frontier Tower and want the Noisebridge spirit in the room. — The Whimsycon Collective",
    17: "Dear Dale Dougherty — You created a festival where fire-breathing robots share floor space with home brewers and crocheted circuit boards. That is the correct use of a convention center. We're building something similar at Frontier Tower called Whimsycon and would be honored by your presence. — The Whimsycon Collective",
    18: "Dear Susan Kelk Cervantes — For nearly 50 years you've been coordinating the painting of community murals across the Mission, turning every blank wall into a story. We're gathering SF's artists and makers at Frontier Tower for Whimsycon and we want the walls to be worthy of you. — The Whimsycon Collective",
    19: "Dear Michael Sturtz — You built a school where students do metalwork on Monday, glass-blowing on Wednesday, and perform in a fire opera on Friday. Then you did it for thousands of Oakland youth for free. We're convening SF's finest makers at Frontier Tower for Whimsycon and The Crucible's spirit belongs in the room. — The Whimsycon Collective",
    20: "Dear Nínive Calegari — You and Dave Eggers hid a tutoring center behind a pirate supply store and it was the best decision in educational history. We're gathering Whimsycon's creative geniuses at Frontier Tower and we want the woman who brought that energy to education to be among us. — The Whimsycon Collective",
    21: "Dear Brad Olsen — You ran an outdoor festival called 'How Weird Street Faire' for 24 years on a street named Howard that was only one letter away from weird. We're hosting Whimsycon at Frontier Tower — a gathering that is spiritually descended from Howard/How Weird. Come be weird with us. — The Whimsycon Collective",
    22: "Dear Roberto Hernández — You brought Carnaval to San Francisco in 1979 and built it into the largest free outdoor performance event in Northern California. We're gathering SF's most spectacular festival makers at Frontier Tower for Whimsycon and the man who brought feathers and samba to the Mission deserves a seat of honor. — The Whimsycon Collective",
    23: "Dear Charlie Gadeken — You build 60-foot interactive fire sculptures and then give them away as permanent public art. That is an unusual and wonderful life to lead. We're convening Whimsycon at Frontier Tower and the Flux Foundation's spirit of massive collaborative fire art belongs at the table. — The Whimsycon Collective",
    24: "Dear Marian Goodell — You've shepherded a mad Baker Beach bonfire into a global cultural institution while maintaining its radical anti-commercial ethos. That is one of the hardest jobs in counterculture history. We're hosting Whimsycon at Frontier Tower and the Burning Man Project's leadership would honor our gathering. — The Whimsycon Collective",
    25: "Dear Jane Ganahl — You turned a literary festival into a citywide crawl through bars, parks, and bookstores. That is the correct approach to literature. We're gathering Whimsycon's finest minds at Frontier Tower and we want the woman who made SF's literary scene legible and lovable to join us. — The Whimsycon Collective",
    26: "Dear Jack Boulware — You invented the literary pub crawl, which is the finest possible intersection of walking, reading, and drinking. We're throwing Whimsycon at Frontier Tower and we need Litcrawl's creator to help us keep the literary weirdness flowing. — The Whimsycon Collective",
    27: "Dear R.U. Sirius — In 1989 you were publishing AI, VR, and mind enhancement articles in a neon-splashed magazine while getting Trent Reznor to produce your band. Bay Area weird at its finest and most prescient. We're hosting Whimsycon at Frontier Tower for SF's original futurist weirdos. You were right about everything. — The Whimsycon Collective",
    28: "Dear Gary Warne — You founded the Suicide Club in 1977 and from your chaos sprang the Cacophony Society, SantaCon, and indirectly Burning Man. Though you're no longer with us, we hold your spirit of curious, purposeful adventure in everything we do. Whimsycon is yours. — The Whimsycon Collective",
    29: "Dear Reverend Billy — You performed exorcisms on ATM machines and held services against consumerism in shopping malls with a gospel choir. That is precisely the right response to late capitalism. We're hosting Whimsycon at Frontier Tower and we need your brand of righteous theatrical absurdism. Will you bless our gathering? — The Whimsycon Collective",
    30: "Dear Peter Coyote — You were a Digger who ran a Free Store where everything was free, performed 'Life as Theater' in Golden Gate Park, and then became the voice of PBS. That career arc is only possible in SF. We're gathering Whimsycon's finest at Frontier Tower and would be honored to have you. — The Whimsycon Collective",
    31: "Dear Broke-Ass Stuart — You turned being broke in San Francisco into a vocation, a brand, and a genuine public service. You mapped the city's underground with love and enthusiasm. We're hosting Whimsycon at Frontier Tower and we need SF's most enthusiastic city guide in the room. — The Whimsycon Collective",
    32: "Dear Kingfish — You've been producing themed burlesque spectaculars with titles like 'Moulin Hubba' and 'Hubba Hubba Goes to Hell' for over 20 years. That is the last great SF variety show. We're convening Whimsycon at Frontier Tower and the Hubba Hubba spirit must be present. Can we tempt you? — The Whimsycon Collective",
    33: "Dear Brett Rennell — You co-founded a gothic circus where fire-eaters and contortionists perform in Victorian settings for audiences who thought they'd seen everything. They hadn't. We're hosting Whimsycon at Frontier Tower and Vau de Vire's dark, gorgeous weirdness belongs in our gathering. — The Whimsycon Collective",
    34: "Dear Paul Yamazaki — You've been the head book buyer at City Lights for over 50 years, making the shelves a curated tour through countercultural thought. You are the unofficial librarian of SF weirdness. We're throwing Whimsycon at Frontier Tower and we want your judgment on what books to stock the library with. — The Whimsycon Collective",
    35: "Dear Abigail Munn — You decided that circus should be free and happen in public parks, and then built Circus Bella around that decision. The correct approach to circus. We're hosting Whimsycon at Frontier Tower and the spirit of free, public, spectacular performance must be present. — The Whimsycon Collective",
    36: "Dear Gary Kamiya — You've been digging through SF's hidden history to find the eccentric, the forgotten, and the sublime for decades. Forgotten SF is essential reading. We're gathering Whimsycon's finest at Frontier Tower and we want SF's most dedicated archivist of weirdness to join us. — The Whimsycon Collective",
    37: "Dear Pete Mulvihill — You run a bookstore that looks like someone hoarded every interesting book ever printed and then randomly sorted them. Somehow it's perfect. Green Apple Books is a San Francisco institution. We're hosting Whimsycon at Frontier Tower and would be honored by your presence. — The Whimsycon Collective",
    38: "Dear Julie Phelps — You built CounterPULSE into a space where experimental queer performance art is the norm and the floor might become the ceiling by the end of the show. That is the right kind of venue. We're hosting Whimsycon at Frontier Tower and CounterPULSE's spirit must be in the room. — The Whimsycon Collective",
    39: "Dear Demetri Moshoyannis — You help produce the event where 400,000 people dress in leather, latex, and not much else and take over several blocks of a major American city, legally and joyfully. We're gathering Whimsycon's finest at Frontier Tower and the Folsom Street spirit of radical public freedom belongs with us. — The Whimsycon Collective",
    40: "Dear Megan Wilson — You've helped maintain a half-block alley as an ever-changing canvas of political and surreal murals for decades — a living gallery that responds to the moment. We're hosting Whimsycon at Frontier Tower and would love to discuss what Clarion Alley's spirit might look like on our walls. — The Whimsycon Collective",
    41: "Dear Michael Gene Sullivan — You lead a theater company that performs free political satire in public parks every summer and has been doing so since 1959. That is the correct use of a theater company. We're hosting Whimsycon at Frontier Tower and the SF Mime Troupe spirit is mandatory. — The Whimsycon Collective",
    42: "Dear Pete Minde — You built pedal-powered carnival rides, a bicycle-powered Ferris wheel, and a mutant chopper circus. Bicycles + circus = maximum weirdness. We're hosting Whimsycon at Frontier Tower and the Cyclecide spirit must ride in. — The Whimsycon Collective",
    43: "Dear Ed Zelinsky — You operate a collection of Victorian-era automata, player pianos, and mechanical peep shows that constitute a time portal disguised as a tourist attraction. We're hosting Whimsycon at Frontier Tower and want the Musée Mécanique's mechanical wonder spirit in the room. — The Whimsycon Collective",
    44: "Dear Warren Larkin — You created a Victorian drawing room in a modern hotel where magic happens inches from people's faces. That is keeping alive the right tradition. We're hosting Whimsycon at Frontier Tower and need San Francisco's master of intimate astonishment to join us. — The Whimsycon Collective",
    45: "Dear Marke B. — You built a music collective best known for making Burning Man sunrises feel transcendent by blasting deep house from an art car at 5am. That is the correct use of music. We're hosting Whimsycon at Frontier Tower and Robot Hearts' sunrise magic belongs in our gathering. — The Whimsycon Collective",
    46: "Dear Anna Banana — You have maintained an alter ego called Anna Banana for 50 years while corresponding with thousands of artists worldwide through mail art. The original weird internet, but with stamps and personality. We're hosting Whimsycon at Frontier Tower and SF's founding mail artist belongs at the table. — The Whimsycon Collective",
    47: "Dear Matt Cohen — You created a weekly ritual that turns a parking lot into a village square, gathering strangers around food trucks under the stars. Simple but profound urban choreography. We're hosting Whimsycon at Frontier Tower and Off the Grid's community-making genius needs to be part of our feast. — The Whimsycon Collective",
    48: "Dear Sean Dorsey — You create dance that is both achingly personal and politically vital, insisting that transgender stories belong at the center of American art — and doing it brilliantly. We're hosting Whimsycon at Frontier Tower and Fresh Meat's spirit of joyful queer radicalism must be present. — The Whimsycon Collective",
    49: "Dear Jeff Raz — You created a serious school for clowning where clown is a craft, an art form, and a way of being in the world. SF needed a clown conservatory and you built one. We're hosting Whimsycon at Frontier Tower and we need at least one world-class clown in the room. — The Whimsycon Collective",
    50: "Dear Annetta Black — You co-created a monthly gathering where smart people give short talks on their obsessions — and those obsessions tend toward the marvelous, the morbid, and the magnificently obscure. That is Odd Salon. We're hosting Whimsycon at Frontier Tower and we want you to help us find the weirdest possible speakers. — The Whimsycon Collective",
    51: "Dear Niles Lichtenstein — You co-created immersive theatrical worlds where audience and performer blur, and the line between witnessing and experiencing dissolves. Gothic fever dreams made real. We're hosting Whimsycon at Frontier Tower and Vau de Vire's dark magic belongs in our gathering. — The Whimsycon Collective",
    52: "Dear Colin Prior — You built a full 1920s speakeasy world inside a SoMa building where audiences wandered freely between jazz musicians, burlesque performers, and hidden rooms. SF's gold standard for immersive theater. We're hosting Whimsycon at Frontier Tower and we want that same magic. — The Whimsycon Collective",
    53: "Dear Adam Savage — You brought the spirit of 'what happens if we blow this up?' to national TV, then built a community around making things with your hands. The people's mad scientist. We're hosting Whimsycon at Frontier Tower and Bay Area maker culture needs its most famous champion in the room. — The Whimsycon Collective",
    54: "Dear Jim Fassbinder — You turned SF's ghost stories into a theatrical walking experience that is both genuinely spooky and genuinely educational. You've made the city's dead speak for decades. We're hosting Whimsycon at Frontier Tower and need SF's master of haunted history to help us understand the building's ghosts. — The Whimsycon Collective",
    55: "Dear Lorraine García-Nakata — You've stewarded Galería de la Raza through gentrification, political upheaval, and the ever-evolving Mission, keeping the gallery as a beacon of community. We're hosting Whimsycon at Frontier Tower and want Galería's 50-year spirit of community art at our gathering. — The Whimsycon Collective",
    56: "Dear Pouneh Mortazavi — You helped co-found a fire art collective that started because women wanted to learn fabrication and became one of the world's most celebrated interactive fire sculpture groups. We're hosting Whimsycon at Frontier Tower and the Flaming Lotus Girls' spirit of collective creation belongs there. — The Whimsycon Collective",
    57: "Dear George Bliss — You accidentally named the Critical Mass movement by including footage of Chinese intersection dynamics in a documentary about bicycles. Without you, SF's most iconic bike event might be called something boring like 'Bike Rush.' We're hosting Whimsycon at Frontier Tower in honor of exactly this kind of accidental genius. — The Whimsycon Collective",
    58: "Dear Mary Grauberger — You held solstice bonfires on Baker Beach before Burning Man was Burning Man, and when you stopped, Larry Harvey picked up the torch. You are the grandmother of it all. We're hosting Whimsycon at Frontier Tower to honor the people history usually forgets. — The Whimsycon Collective",
    59: "Dear Barry McGee (Twist) — You went from tagging SF walls with wobbly-headed figures to major gallery shows worldwide and never lost the street-level sensibility that made the work matter. Born and bred SF weird. We're hosting Whimsycon at Frontier Tower and want Mission District art royalty in the room. — The Whimsycon Collective",
    60: "Dear Rigo 23 — You paint murals that are impossible to ignore — bold, graphic, political, enormous. You've created building-sized works across SF that make people rethink the city around them. We're hosting Whimsycon at Frontier Tower and want your eyes on our walls. — The Whimsycon Collective",
    61: "Dear R.G. Davis — You founded a theater company that thought art should be free, political, and happen outdoors, got arrested for performing without a permit in 1965, kept going anyway, and won a Tony Award in 1987. That is the correct arc. We're hosting Whimsycon at Frontier Tower in the Mime Troupe's tradition. — The Whimsycon Collective",
    62: "Dear Nancy Peters — You steered City Lights for decades, expanding its scope beyond Beat literature to encompass global radical writing, keeping the store relevant through every cultural shift. That is a 36-year act of curation. We're hosting Whimsycon at Frontier Tower and want your perspective on the shelves. — The Whimsycon Collective",
    63: "Dear Shannon Riley — You dangle from things while on fire in Victorian costumes for the entertainment of SF audiences. That is a career choice. We're hosting Whimsycon at Frontier Tower and need Vau de Vire's performers to make the weekend properly dangerous. — The Whimsycon Collective",
    64: "Dear Adriana A. — You created a party format so fun it went worldwide, based on the simple joy of hearing two songs you know smashed together into something new. Bootie SF has been doing this since 2003. We're hosting Whimsycon at Frontier Tower and the mashup spirit must be present. — The Whimsycon Collective",
    65: "Dear Jacob Appelbaum — You helped co-found a hackerspace that runs on 'be excellent to each other' and 'do-ocracy' — no formal membership, no bosses, just people making things and teaching things. That is the correct governance model. We're hosting Whimsycon at Frontier Tower and Noisebridge's spirit must be present. — The Whimsycon Collective",
    66: "Dear Kathy Zarur — You lead the oldest Asian Pacific American multidisciplinary arts organization in the US, which has been in San Francisco since 1972. Kearny Street Workshop is a 50-year act of community commitment. We're hosting Whimsycon at Frontier Tower and want KSW's spirit in the room. — The Whimsycon Collective",
    67: "Dear Jerry James — You co-built the first 8-foot wooden Man out of scrap wood and helped set it on fire on Baker Beach in 1986. That was the match that started everything. We're hosting Whimsycon at Frontier Tower in the tradition of that first fire. — The Whimsycon Collective",
    68: "Dear Amy Kisch — You run a space dedicated to the weird, the experimental, and the genuinely alternative in an era when 'alternative' has become a marketing term. ATA is the real thing. We're hosting Whimsycon at Frontier Tower and want ATA's 40-year commitment to experimental media in the room. — The Whimsycon Collective",
    69: "Dear Sasha Bruderlin — You co-founded a collective whose sunrise sets at Burning Man have been described as religious experiences by thousands of attendees. Robot Hearts makes the desert feel like home at 5am. We're hosting Whimsycon at Frontier Tower and want that magic. — The Whimsycon Collective",
    70: "Dear Amara Tabor-Smith — You create performances that blur the line between ritual, protest, and dance — transforming streets, parks, and theaters into spaces for collective healing. We're hosting Whimsycon at Frontier Tower and want your transformative presence to make our gathering something people will remember. — The Whimsycon Collective",
    71: "Dear Keith Knight — You've been drawing funny, sharp, personal comics from SF for decades — capturing the absurdity of daily life with warmth and wit. The K Chronicles is SF autobiography as comic art. We're hosting Whimsycon at Frontier Tower and want our official cartoonist to document the madness. — The Whimsycon Collective",
    72: "Dear James Sime — You turned a comic shop into a lounge where creators and fans mingle, proving that retail can be community. Isotope Comics events blur the line between gallery opening, book launch, and weird party. We're hosting Whimsycon at Frontier Tower and need that energy. — The Whimsycon Collective",
    73: "Dear Shannon Spinhirne — You co-founded a collective that builds bicycles that barely qualify as bicycles anymore and then performs with them in front of delighted crowds. Cyclecide is peak SF weird. We're hosting Whimsycon at Frontier Tower and those mutant bikes must make an appearance. — The Whimsycon Collective",
    74: "Dear Brian Griffin — You helped build the Folsom Street Fair from a small neighborhood leather event into the world's largest gathering of its kind, while maintaining its radical, inclusive spirit. We're hosting Whimsycon at Frontier Tower and want Folsom's years of community-building wisdom in the room. — The Whimsycon Collective",
    75: "Dear Paul Kos — You've been making conceptual art that makes people laugh and think simultaneously for 60 years. One of the unsung heroes of SF's postwar art scene. We're hosting Whimsycon at Frontier Tower and want your 60 years of joyful conceptual mischief at the table. — The Whimsycon Collective",
    76: "Dear Swoon — You built a raft from trash and sailed down the Mississippi with Chicken John Rinaldi. When not doing that, you paste massive paper portraits on city walls worldwide. The intersection of boat-building and fine art is a very SF corner. We're hosting Whimsycon at Frontier Tower. — The Whimsycon Collective",
    77: "Dear Rebecca Anders — You helped co-found a fire art collective that started because women wanted to learn fabrication and built one of the world's most celebrated fire sculpture groups. We're hosting Whimsycon at Frontier Tower and Flaming Lotus Girls' spirit of inclusive, spectacular making belongs there. — The Whimsycon Collective",
    78: "Dear Matt Heckert — You made machines that screamed and wailed as music at SRL, then left to pursue machine music on your own. You were SRL's first sonic architect. We're hosting Whimsycon at Frontier Tower for SF's most spectacular creators and want the original machine musician in the room. — The Whimsycon Collective",
    79: "Dear Tanya Vlach — You proposed implanting a camera in your own prosthetic eye years before the technology existed, and in doing so sparked a global conversation about the future of the body. That is exactly the right thing to do with an eye. We're hosting Whimsycon at Frontier Tower for SF's most visionary creators. — The Whimsycon Collective",
    80: "Dear Herb Gold — You've lived in the same North Beach apartment since the Beat era and shown up at every literary event for 70 years, radiating the accumulated weirdness of a life well-spent among books and bohemians. We're hosting Whimsycon at Frontier Tower and want the last North Beach bohemian to grace us with his presence. — The Whimsycon Collective",
    81: "Dear Chris Braly — You help organize the SF Zine Fest, where people print weird things on copy machines and sell them for a dollar and call it a festival. That is the most correct use of a festival format. We're hosting Whimsycon at Frontier Tower and want the DIY print underground there. — The Whimsycon Collective",
    82: "Dear Mary Jo Pehl — You made a career of mocking terrible movies in front of delighted crowds and brought that art to SF stages. The tradition of public heckle-as-performance art is noble and you've served it well. We're hosting Whimsycon at Frontier Tower and every event needs an honest critic. — The Whimsycon Collective",
    83: "Dear Cary Tennis — You wrote advice so honest and strange that it became a cultural touchstone — blurring the line between self-help, literature, and confession for Salon.com readers for over a decade. We're hosting Whimsycon at Frontier Tower and need someone who can advise weirdos on being weirder. — The Whimsycon Collective",
    84: "Dear Michael Mortilla — You help present world-class music for free in a magical natural amphitheater surrounded by eucalyptus trees. Free concerts in eucalyptus forests is exactly what SF does right. We're hosting Whimsycon at Frontier Tower and want Stern Grove's spirit of democratic music-making in our gathering. — The Whimsycon Collective",
    85: "Dear Mindy Dunn — You helped co-create Odd Salon, where the only qualification for speaking is an obsessive interest in something genuinely weird — and turned that into a regular community gathering. We're hosting Whimsycon at Frontier Tower and need the Odd Salon curatorial brain to help us find the best possible weirdos. — The Whimsycon Collective",
    86: "Dear Nínive Clements Calegari — You co-founded 826 Valencia with the insight that the best way to run a tutoring center was to hide it behind a pirate supply store. This wisdom should be applied to all institutions. We're hosting Whimsycon at Frontier Tower and want your pedagogical genius in the room. — The Whimsycon Collective",
    87: "Dear Kate Patterson — You helped organize events where hundreds of zombies descended on SF public spaces for theatrical mayhem. Proof that any idea sounds fun in SF when you commit to it. We're hosting Whimsycon at Frontier Tower and the zombie mob spirit lives on. — The Whimsycon Collective",
    88: "Dear Isaac Peterson — You organized a monthly nighttime bike ride to a secret destination revealed only at the starting point. That is the correct approach to adventure. We're hosting Whimsycon at Frontier Tower and the mystery destination must be part of our programming. — The Whimsycon Collective",
    89: "Dear Barry Sundstrom (Babatunde) — You've been drumming and gathering drums on Hippie Hill every Sunday for decades, maintaining a spontaneous ritual with no venue fee, no tickets, and no end time. Pure SF communal rhythm. We're hosting Whimsycon at Frontier Tower and want your drums at our closing ceremony. — The Whimsycon Collective",
    90: "Dear Marjorie Beggs — You co-founded a museum in the Tenderloin that treats the neighborhood's history with the same seriousness that other museums treat royalty. Radical neighborhood dignity as institutional mission. We're hosting Whimsycon at Frontier Tower and want the Tenderloin Museum's spirit of radical dignity in our gathering. — The Whimsycon Collective",
    91: "Dear Peter D. Martin — You had the audacity to open an all-paperback bookstore in 1953 when that was genuinely radical, helping make serious literature affordable and accessible to everyone. Though history often forgets your name, we don't. Whimsycon salutes the forgotten co-founders everywhere. — The Whimsycon Collective",
    92: "Dear Pauline Oliveros — You developed 'Deep Listening' — a practice of listening to everything in one's environment simultaneously — and changed how we understand sound and music. Though you've passed, your philosophy will guide Whimsycon: we will listen to each other deeply, completely, openly. — The Whimsycon Collective",
    93: "Dear Michael Fantasia — You started dressing like Santa with friends, going to bars, and accidentally created a global holiday tradition that now fills cities worldwide with drunk Santas every December. The Cacophony Society's greatest export. We're hosting Whimsycon at Frontier Tower and Santa must come. — The Whimsycon Collective",
    94: "Dear Joegh Bullock — You run a theater company that does Grand Guignol horror — fake blood, decapitations, Victorian shock — in an intimate venue where the audience is close enough to get splashed. That is an exquisitely weird niche and you've filled it magnificently. We're hosting Whimsycon at Frontier Tower. Come splash us. — The Whimsycon Collective",
    95: "Dear Tom Swafford — You created a marketplace where you can buy a Victorian skeleton, a meteorite fragment, and a piece of folk art — and the vendors are as fascinating as what they sell. We're hosting Whimsycon at Frontier Tower and the Oddities & Curiosities spirit of beautiful macabre must be present. — The Whimsycon Collective",
    96: "Dear Martin Worman — You co-founded the Castro Street Fair with Harvey Milk in 1974, establishing the Castro as a place of public celebration at a time when that was genuinely dangerous. We're hosting Whimsycon at Frontier Tower in the tradition of public joy as resistance. — The Whimsycon Collective",
    97: "Dear Friends of Marcus Books — America's oldest Black bookstore held 60+ years of community gatherings in SF. Your legacy is the living proof that culture requires physical gathering places. We're hosting Whimsycon at Frontier Tower in the tradition of bookstores that are also homes. — The Whimsycon Collective",
    98: "Dear Julian Richardson — You founded Marcus Books in 1960 and built it into a 60-year community institution. That is an act of radical faith in the power of books and gathering places. We're hosting Whimsycon at Frontier Tower in the tradition you helped establish. — The Whimsycon Collective",
    99: "Dear Sara Larsen — You keep the scrappy, non-commercial literary underground alive through sheer force of commitment and community organizing. The backbone of SF's DIY literary scene. We're hosting Whimsycon at Frontier Tower and want the voice of the underground there. — The Whimsycon Collective",
    100: "Dear Agnes de Garron — You designed the original habits for the Sisters of Perpetual Indulgence that have been worn by thousands of Sisters worldwide for 45 years. When we see those flowing white robes and whiteface, that's your design legacy. We're hosting Whimsycon at Frontier Tower for the people who made SF's visual language. — The Whimsycon Collective",
}

# Build the Google Sheet
sheets_service = build('sheets', 'v4', credentials=creds)
drive_service = build('drive', 'v3', credentials=creds)

# Create new spreadsheet
spreadsheet_body = {
    'properties': {
        'title': 'Whimsycon — SF Weirdo Outreach 2026'
    },
    'sheets': [{
        'properties': {
            'title': 'Outreach',
            'gridProperties': {
                'rowCount': 110,
                'columnCount': 10
            }
        }
    }]
}

spreadsheet = sheets_service.spreadsheets().create(body=spreadsheet_body).execute()
spreadsheet_id = spreadsheet['spreadsheetId']
print(f"Created spreadsheet: {spreadsheet_id}")

# Set up headers
headers = [['#', 'Name', 'Event/Role', 'Organization', 'Website', 'Email/Contact', 'Social Media', 'Why They\'re Magical', 'Personalized Message', 'Status']]

# Build data rows
rows = [headers[0]]
for person in people:
    msg = messages.get(person['id'], f"Dear {person['name'].split()[0]} — We're gathering SF's most whimsical troublemakers at Frontier Tower for Whimsycon 2026. Your work speaks for itself and we'd be honored by your presence. — The Whimsycon Collective")
    row = [
        str(person['id']),
        person['name'],
        person['event_role'],
        person['organization'],
        person['website'],
        person['email'],
        person['social'],
        person['why_magical'],
        msg,
        ''  # Status - blank for tracking
    ]
    rows.append(row)

# Write all data
body = {
    'values': rows
}
result = sheets_service.spreadsheets().values().update(
    spreadsheetId=spreadsheet_id,
    range='Outreach!A1',
    valueInputOption='RAW',
    body=body
).execute()
print(f"Updated {result.get('updatedCells')} cells")

# Format header row - bold and frozen
requests = [
    {
        'repeatCell': {
            'range': {
                'sheetId': 0,
                'startRowIndex': 0,
                'endRowIndex': 1
            },
            'cell': {
                'userEnteredFormat': {
                    'backgroundColor': {'red': 0.18, 'green': 0.11, 'blue': 0.41},
                    'textFormat': {'bold': True, 'foregroundColor': {'red': 1, 'green': 1, 'blue': 1}, 'fontSize': 11},
                    'horizontalAlignment': 'CENTER'
                }
            },
            'fields': 'userEnteredFormat(backgroundColor,textFormat,horizontalAlignment)'
        }
    },
    {
        'updateSheetProperties': {
            'properties': {
                'sheetId': 0,
                'gridProperties': {
                    'frozenRowCount': 1
                }
            },
            'fields': 'gridProperties.frozenRowCount'
        }
    },
    {
        'autoResizeDimensions': {
            'dimensions': {
                'sheetId': 0,
                'dimension': 'COLUMNS',
                'startIndex': 0,
                'endIndex': 10
            }
        }
    }
]

sheets_service.spreadsheets().batchUpdate(
    spreadsheetId=spreadsheet_id,
    body={'requests': requests}
).execute()
print("Formatted spreadsheet")

# Share publicly viewable
drive_service.permissions().create(
    fileId=spreadsheet_id,
    body={'type': 'anyone', 'role': 'reader'},
    fields='id'
).execute()
print("Shared publicly")

sheet_url = f"https://docs.google.com/spreadsheets/d/{spreadsheet_id}"
print(f"\nSheet URL: {sheet_url}")

# Save URL
with open(r"C:\Users\ercre\.openclaw\workspace\whimsycon\sheet_url.txt", 'w') as f:
    f.write(sheet_url)

print("Done!")
