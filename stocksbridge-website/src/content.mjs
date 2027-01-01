// All copy, prices and times live here. Edit this file, run `npm run build`, done.
export const site = {
  name: 'Stocksbridge Community Leisure Centre', short: 'Stocksbridge CLC',
  phone: '0114 288 3792', tel: '+441142883792',
  email: 'admin@stocksbridgeclc.co.uk', groupEmail: 'group.bookings@stocksbridgeclc.co.uk',
  address: ['Moorland Drive', 'Stocksbridge', 'Sheffield', 'S36 1EG'],
  map: 'https://www.google.com/maps/search/?api=1&query=Stocksbridge+Community+Leisure+Centre+S36+1EG',
  facebook: 'https://www.facebook.com/stocksbridgeclc', charity: '1153527',
  // [open, close] in minutes after midnight, Sunday first
  hours: [[480, 780], [390, 1260], [390, 1260], [390, 1260], [390, 1260], [390, 1260], [420, 1080]],
  hoursText: [['Monday to Friday', '6.30am – 9pm'], ['Saturday', '7am – 6pm'], ['Sunday', '8am – 1pm']],
  timetableNote: 'Times follow the December 2026 class timetable and the clubs page. They can change in school holidays, so ring before a special trip.',
};

export const swimPrices = { from: '20 April 2026', adult: [6.75, 5.75], junior: [5.75, 4.75], family: [20.75, 17.5], under5: [1, 1] };

// day 0 = Sunday. kind: class | water | sport | kids | club
const s = (day, start, end, name, room, kind, page, note) => ({ day, start, end, name, room, kind, page, note });
export const timetable = [
  s(1, '11:15', '12:00', 'Aqua Fit', 'Main pool', 'water', 'swim'),
  s(1, '12:00', '12:45', 'Chairaerobics', 'Bowls hall', 'class', 'classes'),
  s(1, '16:45', '17:30', 'Fun Football', 'Sports hall', 'kids', 'kids', '£2'),
  s(1, '18:00', '19:30', 'Tang Soo Do', 'Martial arts club', 'club', 'clubs'),
  s(1, '19:15', '20:00', 'Aqua Deep', 'Main pool', 'water', 'swim'),
  s(1, '19:45', '20:30', 'BoxFit', 'Bowls hall', 'class', 'classes'),
  s(2, '10:30', '12:00', 'U3A Racketball', 'Squash courts', 'club', 'clubs', '£4, first one free'),
  s(2, '11:00', '12:00', 'Zumba Gold', 'Sports hall', 'class', 'classes'),
  s(2, '14:00', '17:00', 'U3A Bridge', 'Card group', 'club', 'clubs'),
  s(2, '15:30', '16:30', 'Teen Gym', 'Gym', 'kids', 'kids', '£4, ages 12–16'),
  s(2, '18:00', '19:00', 'Manenki Karate', 'Martial arts club', 'club', 'clubs'),
  s(2, '18:30', '19:15', 'Indoor Group Cycling', 'Activity room', 'class', 'classes'),
  s(2, '19:30', '20:15', 'Pilates', 'Bowls hall', 'class', 'classes'),
  s(3, '06:45', '07:30', 'Indoor Group Cycling', 'Activity room', 'class', 'classes'),
  s(3, '10:45', '12:15', 'Beginners Tai Chi', 'Moorland Suite', 'class', 'classes'),
  s(3, '11:30', '12:15', 'Aqua Care', 'Small pool', 'water', 'swim'),
  s(3, '11:30', '14:00', 'Young at Heart badminton', 'Sports hall', 'sport', 'sports', 'Ages 40+'),
  s(3, '13:00', '14:30', 'Tai Chi', 'Moorland Suite', 'class', 'classes'),
  s(3, '18:00', '18:45', 'Pilates', 'Bowls hall', 'class', 'classes'),
  s(3, '19:00', '20:30', 'Tang Soo Do', 'Martial arts club', 'club', 'clubs'),
  s(3, '19:15', '20:00', 'Aqua Fit', 'Small pool', 'water', 'swim'),
  s(4, '10:00', '10:45', 'BoxFit', 'Activity room', 'class', 'classes'),
  s(4, '11:00', '11:45', 'Chairaerobics', 'Sports hall', 'class', 'classes'),
  s(4, '18:30', '19:15', 'Yoga', 'Moorland Suite', 'class', 'classes'),
  s(4, '18:30', '19:30', 'Yoga', 'Activity room', 'class', 'classes'),
  s(4, '19:00', '21:00', 'Squash league', 'Squash courts', 'sport', 'sports', 'Ages 16+'),
  s(4, '19:15', '20:00', 'Junior Swimfit', 'Main pool', 'water', 'swim'),
  s(4, '19:15', '20:15', 'Swimfit', 'Main pool', 'water', 'swim'),
  s(5, '09:30', '10:30', 'Zumba Gold', 'Sports hall', 'class', 'classes'),
  s(5, '14:00', '14:45', 'Aqua Fit', 'Small pool', 'water', 'swim'),
  s(5, '15:30', '16:30', 'Teen Gym', 'Gym', 'kids', 'kids', '£4, ages 12–16'),
  s(5, '15:30', '16:30', 'Youth Night', 'Gym and football', 'kids', 'kids', 'Ages 12–16'),
  s(5, '17:45', '18:45', 'Karate Zone', 'Martial arts club', 'club', 'clubs', 'Free taster for children'),
  s(5, '20:00', '', 'Sheffield Sub Aqua Club', 'Pool', 'club', 'clubs'),
  s(0, '10:15', '11:30', 'Yoga', 'Bowls hall', 'class', 'classes'),
];

// The exploded building on the home page. Order matches ROOMS in models.js
export const rooms = [
  { id: 'roof', flood: 'pool', title: 'Lift the lid', text: 'Five rooms under one roof on Moorland Drive. Keep scrolling and we’ll take it apart.' },
  { id: 'gym', flood: 'yellow', title: 'The gym', text: 'Cardio, resistance and free weights, looking straight out across the valley. Your first visit starts with a free induction.', facts: [['30+', 'machines'], ['Free', 'induction']], link: 'gym' },
  { id: 'squash', flood: 'pool', title: 'The squash courts', text: 'Squash and racketball on courts with their own viewing galleries, and a league every Thursday night.', facts: [['45', 'minute bookings'], ['20%', 'member discount']], link: 'sports' },
  { id: 'hall', flood: 'green', title: 'The sports hall', text: 'Badminton, football, trampolining and gymnastics. Take the full hall or half of it.', facts: [['5', 'badminton courts'], ['400', 'spectator seats']], link: 'sports' },
  { id: 'bowls', flood: 'coral', title: 'The bowls hall', text: 'The largest indoor bowls hall in the area, so a wet Tuesday never stops play.', facts: [['4', 'lanes'], ['37 × 19', 'metres']], link: 'sports' },
  { id: 'pool', flood: 'yellow', title: 'The pools', text: 'One for lengths, one for learning. The small pool is kept at 30°C for babies, beginners and aqua classes.', facts: [['25 m', 'main pool'], ['30°C', 'small pool']], link: 'swim' },
];

export const tiles = [
  ['Swimming', 'swim', 'ring', 'yellow'], ['Gym', 'gym', 'dumbbell', 'coral'], ['Fitness classes', 'classes', 'kettlebell', 'pool'],
  ['Badminton', 'sports#badminton', 'shuttle', 'green'], ['Squash & racketball', 'sports#squash', 'racket', 'yellow'], ['Football', 'sports#football', 'football', 'coral'],
  ['Indoor bowls', 'sports#bowls', 'bowl', 'pool'], ['Yoga, pilates & tai chi', 'classes', 'mat', 'green'], ['Kids & teens', 'kids', 'castle', 'pool'],
  ['Clubs', 'clubs', 'trophy', 'green'], ['Café', 'visit#cafe', 'mug', 'yellow'], ['Hire a space', 'hire', 'football', 'coral'],
].map(([name, href, img, colour]) => ({ name, href, img, colour }));

const ring = `<a href="tel:${site.tel}">${site.phone}</a>`;
const mail = `<a href="mailto:${site.email}">${site.email}</a>`;

/* Block types: text, list (cards of facts), table, sessions, calculator, hire, split, hours */
export const pages = {
  swim: {
    nav: 'Swimming', title: 'Get in, it’s lovely', seo: 'Swimming, lessons and pool prices', flood: 'pool', img: 'ring',
    lead: 'Two indoor pools. A 25 metre main pool for lengths, and a 10 metre small pool at a bath-warm 30°C.',
    blocks: [
      { t: 'calculator' },
      { t: 'list', h: 'Pick your lane', items: [
        ['Lane swimming', 'Heads down, lengths done. Main pool.'],
        ['Family swims and splash', 'Open water for everyone, plus fun and inflatable sessions.'],
        ['Parent and child', 'Under-5s and their grown-ups in the warm pool. Baby splash, Wrigglers and Tiddlers sessions too.'],
        ['Over 50s', 'A calmer swim with familiar faces.'],
        ['Ladies only', 'Women-only time in the water.'],
        ['Aqua classes', 'Aqua Fit, Aqua Care, Aqua Deep and Swimfit, all on the timetable below.'],
      ] },
      { t: 'sessions', h: 'Water classes this week', kinds: ['water'] },
      { t: 'split', h: 'Learn to swim', img: 'room-pool', body: `<p>Your Swim School follows the national Learn to Swim stages, from first splash up to stage 7 and beyond.</p><p>Children’s lessons are for ages 5 and over, and beginners start in the 30°C pool. Ring ${ring} for the next space and current lesson prices.</p>`, id: 'lessons' },
      { t: 'split', h: 'Pool parties', img: 'castle', body: `<p>Take over the pool for a birthday. Since January 2026 parties are pool hire only, without food afterwards.</p><p>Members get 20% off children’s pool parties.</p>`, link: ['Ask about a party', 'hire'] },
      { t: 'text', h: 'Before you swim', body: `<p>Every session is pre-booked, up to one week ahead, on ${ring}. Peak is after 3.30pm on weekdays and all day at weekends.</p><p>There are lockers, showers and a disabled changing room and toilet poolside. The small pool has step access.</p>` },
    ],
  },
  gym: {
    nav: 'Gym', title: 'Lift with a view', seo: 'Gym and teen gym', flood: 'yellow', img: 'dumbbell',
    lead: 'More than 30 machines, free weights and a mat area, with the whole valley out of the window.',
    blocks: [
      { t: 'list', h: 'How it works', ordered: true, items: [
        ['Ring for your induction', 'It’s free, and everyone does one before their first session.'],
        ['Get a programme', 'Gym & Swim members get a personalised fitness programme from the team.'],
        ['Come when you like', 'The gym opens with the building, from 6.30am on weekdays.'],
      ] },
      { t: 'split', h: 'What’s in there', img: 'room-gym', body: '<ul><li>Cardio and resistance machines</li><li>Free weights and punch bags</li><li>Mat and stretching area</li><li>A separate activity room for cycling and BoxFit</li><li>Changing rooms, showers and lockers</li></ul>' },
      { t: 'table', h: 'Teen gym, ages 12–16', id: 'teen', rows: [['One session', '£4.00'], ['A week of sessions', '£6.00'], ['Monthly membership', '£25.50'], ['12 months paid upfront, includes a free month', '£276.00']], note: 'Tuesdays and Fridays, 3.30pm to 4.30pm.' },
      { t: 'text', h: 'Personal training', body: `<p>Qualified instructors can work with you one to one for an extra charge. Ask at reception or ring ${ring}.</p>`, link: ['See memberships', 'membership'] },
    ],
  },
  classes: {
    nav: 'Classes', title: 'Move how you like', seo: 'Fitness classes and timetable', flood: 'coral', img: 'kettlebell',
    lead: 'From a 6.45am spin to seated aerobics after lunch. Every level, every age.',
    blocks: [
      { t: 'sessions', h: 'The week', kinds: ['class', 'water'] },
      { t: 'list', h: 'What’s what', items: [
        ['BoxFit', 'Boxing-style intervals. You hit pads, not people.'],
        ['Indoor Group Cycling', '45 minutes on the bike, riding as a group.'],
        ['Zumba Gold', 'Dance fitness at a gentler pace.'],
        ['Chairaerobics', 'A proper workout sitting down, or using the chair for balance.'],
        ['Pilates', 'Slow, controlled work for your core and back.'],
        ['Yoga', 'Stretch, breathe, hold. Some yoga classes are run by outside teachers and aren’t part of membership.'],
        ['Tai Chi', 'Flowing movement for balance. There’s a beginners’ group.'],
        ['Aqua Fit, Aqua Care and Aqua Deep', 'The water takes the weight off your joints. Aqua Deep is the harder one.'],
        ['Swimfit', 'Swimming as a workout, with a junior session alongside.'],
      ] },
      { t: 'text', h: 'Booking a class', body: `<p>All classes are pre-booked, up to one week ahead, on ${ring}. Gym & Swim membership includes the centre’s own classes.</p>`, link: ['See memberships', 'membership'] },
    ],
  },
  sports: {
    nav: 'Sports', title: 'Bring your trainers', seo: 'Badminton, squash, football and bowls', flood: 'green', img: 'racket',
    lead: 'Courts, a hall and four bowling lanes. All indoors, all bookable by the 45 minutes.',
    blocks: [
      { t: 'split', h: 'Badminton', id: 'badminton', img: 'shuttle', body: '<p>Five courts in the main sports hall.</p><p><strong>Young at Heart</strong> is a friendly session for ages 40 and up, Wednesdays 11.30am to 2pm.</p>' },
      { t: 'split', h: 'Squash and racketball', id: 'squash', img: 'room-squash', body: '<p>Every court has its own viewing gallery. Bookings last 45 minutes, and Gym & Swim and Your Leisure members get 20% off.</p><p><strong>Squash league:</strong> Thursdays 7pm to 9pm, ages 16 and over.</p><p><strong>U3A racketball:</strong> Tuesdays 10.30am to 12 noon, £4. Your first session is free and they’ll lend you a racket.</p>' },
      { t: 'split', h: 'Football', id: 'football', img: 'football', body: '<p>Hire the sports hall for a game from £22.95.</p><p><strong>Fun Football</strong> for kids runs Mondays 4.45pm to 5.30pm, £2 a go.</p><p>Walking football runs here too. Ring for the current day.</p>' },
      { t: 'split', h: 'Indoor bowls', id: 'bowls', img: 'room-bowls', body: '<p>Four lanes in a 37 by 19 metre hall, the largest indoor bowls hall in the area. Lanes are booked for 45 minutes, by clubs or just you and a mate.</p>' },
      { t: 'sessions', h: 'Regular sessions', kinds: ['sport', 'club'] },
      { t: 'text', h: 'Book a court or lane', body: `<p>Ring ${ring}. There are peak and off-peak rates, and table tennis is available as well.</p>` },
    ],
  },
  kids: {
    nav: 'Kids & teens', title: 'Burn it off', seo: 'Holiday camps, parties and teen gym', flood: 'yellow', img: 'castle',
    lead: 'Holiday camps, swimming lessons, football, parties and a gym session of their own once they’re 12.',
    blocks: [
      { t: 'list', h: 'By age', items: [
        ['Under 5', 'Baby splash, Wrigglers and Tiddlers in the 30°C pool. Under-5s swim for £1.'],
        ['5 to 12', 'Swimming lessons, sports camps, Fun Football, gymnastics and martial arts.'],
        ['12 to 16', 'Teen Gym and Friday Youth Night, with gym and football.'],
        ['7 to 22', 'Stocksbridge Pentaqua Swimming Club, for swimmers at stage 7 or above.'],
      ] },
      { t: 'sessions', h: 'After school', kinds: ['kids'] },
      { t: 'split', h: 'Holiday sports camps', id: 'camps', img: 'football', body: `<p>For ages 5 to 12, every Tuesday and Thursday in every school holiday, run by qualified activity and sports leaders.</p><p>They fill up quickly. Ring ${ring} for dates and prices.</p>` },
      { t: 'split', h: 'Parties', id: 'parties', img: 'castle', body: '<p>Pool parties, sports parties, or a bouncy castle in the hall. You can hire the Double Trouble inflatable as well.</p><p>Members get 20% off.</p>', link: ['Plan a party', 'hire'] },
      { t: 'text', h: 'Children’s University', body: '<p>The centre is a Children’s University Learning Destination, so activities here can count towards your child’s award.</p>' },
    ],
  },
  clubs: {
    nav: 'Clubs', title: 'Find your lot', seo: 'Clubs at the centre', flood: 'green', img: 'trophy',
    lead: 'More than 20 local clubs use the centre every week. Turn up once and you’ll know everyone by Christmas.',
    blocks: [
      { t: 'list', h: 'Who meets here', items: [
        ['Stocksbridge Pentaqua Swimming Club', 'Ages 7 to 22, stage 7 and above. <a href="https://www.stocksbridgepentaqua.co.uk" rel="noopener">stocksbridgepentaqua.co.uk</a>'],
        ['Stocksbridge Gymnastics Club', 'Non-profit community club, registered with British Gymnastics.'],
        ['Flying Foxes Trampolining', 'Various sessions through the week.'],
        ['Tang Soo Do', 'Mondays 6pm to 7.30pm and Wednesdays 7pm to 8.30pm.'],
        ['Karate Zone', 'Fridays from 5.45pm. Children get a free taster.'],
        ['Manenki Karate', 'Tuesdays 6pm to 7pm.'],
        ['Sheffield Sub Aqua Club', 'Fridays at 8pm in the pool.'],
        ['U3A Racketball', 'Tuesdays 10.30am to 12 noon. £4, first session free.'],
        ['U3A Bridge', 'Tuesdays 2pm to 5pm.'],
        ['Squash league', 'Thursdays 7pm to 9pm, ages 16 and over.'],
      ] },
      { t: 'text', h: 'Get in touch with a club', body: `<p>Clubs run their own memberships. Ring ${ring} or email ${mail} and reception will put you through to the right person.</p>` },
      { t: 'text', h: 'Need a home for yours?', body: '<p>There are halls, pools and rooms to hire by the session, with club rates.</p>', link: ['Hire a space', 'hire'] },
    ],
  },
  hire: {
    nav: 'Hire', title: 'Make it yours', seo: 'Hall, pool and room hire', flood: 'coral', img: 'room-hall',
    lead: 'A birthday, a tournament, a board meeting or a bouncy castle. Tell us what you’re planning.',
    blocks: [
      { t: 'hire' },
      { t: 'list', h: 'The spaces', items: [
        ['Sports hall', 'Full or half, in 45 minute slots. Five badminton courts, seating for up to 400 and a viewing gallery. Football from £22.95 a game.'],
        ['Bowls hall', '37 by 19 metres, four lanes. For clubs or one-off bookings.'],
        ['Main pool', '25 metres, for galas, clubs and parties.'],
        ['Small pool', '10 metres at 30°C, ideal for lessons and little ones’ parties.'],
        ['Meeting room', 'Up to 12 people in boardroom, theatre or horseshoe layout, with Wi-Fi, screen, flip chart and café refreshments.'],
        ['Inflatables', 'The bouncy castle and the Double Trouble.'],
      ] },
      { t: 'text', h: 'Prices', body: `<p>Rates depend on peak or off-peak times, and clubs get their own. Ring ${ring} for a quote on the spot.</p>` },
    ],
  },
  membership: {
    nav: 'Membership', title: 'Join in', seo: 'Membership options', flood: 'pool', img: 'kettlebell',
    lead: 'Four ways to join. All of them help keep a community-run centre open.',
    blocks: [
      { t: 'list', h: 'Choose your membership', big: true, items: [
        ['Your Gym & Swim', 'Unlimited gym and both pools, a personalised programme, the centre’s own classes, and discounts on courts.'],
        ['Your Gym', 'Unlimited gym, with your induction included.'],
        ['Your Swim', 'Unlimited public swimming in both pools: lanes, fun, splash and inflatable sessions, and parent and child.'],
        ['Your Leisure', '20% off squash, racketball, table tennis and badminton.'],
      ] },
      { t: 'table', h: 'Who it’s for', rows: [['Adult', '18 and over'], ['Senior', '60 and over'], ['Junior', '16–18, or full-time students'], ['Family', '2 adults and up to 3 children, or 1 adult and up to 4']], note: 'Extra family members join at half the standard price. Teen gym memberships start at 12.' },
      { t: 'text', h: 'How to join', body: `<p>Online sign-up is paused at the moment. Call in or ring ${ring} and reception will give you today’s prices and set you up.</p>` },
      { t: 'text', h: 'Have a say', body: '<p>You can also become a member of the Trust, which comes with a vote on how the centre is run.</p>', link: ['How the town saved it', 'about'] },
    ],
  },
  about: {
    nav: 'Our story', title: 'Saved by the town', seo: 'Our story, jobs and volunteering', flood: 'coral', img: 'trophy',
    lead: 'In 2013 the council planned to close this place. Stocksbridge had other ideas.',
    blocks: [
      { t: 'list', h: 'How it happened', ordered: true, items: [
        ['January 2013', 'Sheffield City Council announces plans to close the leisure centre and baths because of budget cuts.'],
        ['The fight', 'Locals form 4SLC. There are protests, publicity stunts and a winter swim down the River Don.'],
        ['August 2013', '4SLC becomes a registered charity and takes the centre on.'],
        ['January 2014', 'The dry side reopens, after more than 2,000 hours of volunteer work and materials given by local firms.'],
        ['April 2016', 'The main pool reopens, with help from the Pathway to the Pool appeal.'],
        ['Today', 'The largest community-run leisure centre in the area, open seven days a week.'],
      ] },
      { t: 'list', h: 'More than a gym', items: [
        ['Health and wellbeing', 'The centre leads People Keeping Well in the Community across Stocksbridge and the Upper Don.'],
        ['Volunteer', `More than 50 people give time every week. Email ${mail} to join them.`],
        ['Work here', `Lifeguards, instructors, reception, plus work experience and placements. Ask about vacancies at ${mail}.`],
        ['Donate', `<a href="https://localgiving.org/charity/stocksbridgeclc" rel="noopener">Give through Localgiving</a>.`],
      ] },
      { t: 'text', h: 'The charity', body: `<p>The centre is run by 4SLC for Stocksbridge Leisure Centre Trust, registered charity number ${site.charity}.</p>` },
    ],
  },
  visit: {
    nav: 'Visit', title: 'Come on in', seo: 'Opening times, directions and café', flood: 'yellow', img: 'mug',
    lead: 'On Moorland Drive, S36 1EG. Park outside, and the kettle’s on.',
    blocks: [
      { t: 'hours' },
      { t: 'split', h: 'The café', id: 'cafe', img: 'mug', body: '<p>Tea, snacks and light lunches inside the centre. You don’t need to have exercised first.</p>' },
      { t: 'list', h: 'Good to know', items: [
        ['Parking', 'Free, right outside.'],
        ['Access', 'Accessible toilets, a disabled changing room, and step-free access to most areas.'],
        ['With little ones', 'Baby changing, room for pushchairs, and a play park and field next door.'],
        ['Wi-Fi', 'Free throughout.'],
        ['Changing', 'Showers and lockers on site.'],
      ] },
    ],
  },
};
