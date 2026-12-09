"""Build resources.html from the listings below.

Edit SECTIONS and run from the repo root:
    python3 tools/build_resources.py

Text fields accept a little markdown: [label](url), **bold**, *italic*, `code`.
The header and footer are copied from index.html so every page stays in sync.

Entry fields:
    name   title of the program or resource
    url    link for the title (optional)
    meta   one short line under the title: host, organizer, publisher, who can apply
    desc   one or two sentences
    when   deadline or dates (shown on the right on wide screens)
    us     True when the listing says U.S. citizens / permanent residents only
    tag    short label chip, e.g. a textbook's level
"""
import html, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DISCORD = 'https://discord.gg/p3ByK6sSqW'
ADS = 'https://ui.adsabs.harvard.edu/abs/'

def E(name, url=None, meta=None, desc=None, when=None, us=False, tag=None):
    return dict(name=name, url=url, meta=meta, desc=desc, when=when, us=us, tag=tag)

def entries(title, items, us=False):
    """us=True marks every entry in the block U.S. only."""
    if us:
        for e in items: e['us'] = True
    return dict(kind='entries', title=title, items=items)

def chips(title, items):
    """items: (label, url or None)"""
    return dict(kind='chips', title=title, items=items)

def groups(title, items):
    """items: (label, text)"""
    return dict(kind='groups', title=title, items=items)


# ---------------------------------------------------------------- listings
SECTIONS = [
dict(id='undergraduate', group='Opportunities', title='Undergraduate', nav='Undergraduate',
     blocks=[
    entries('REUs in solar and space physics', us=True, items=[
        E('Boulder Solar Alliance REU', 'https://lasp.colorado.edu/reu/', None,
          'Starts with a one-week summer school.', 'Due 12 Feb 2027'),
        E('UAH / NASA MSFC Heliophysics REU', 'https://www.uah.edu/cspar/reu', None,
          '$7,000 stipend.', 'Opens 1 Jan, due 8 Mar 2027'),
        E('SAO/NSF Solar REU', 'https://www.cfa.harvard.edu/opportunities/graduate-undergraduate-programs/heassp-solar-physics-reu-program',
          None, None, 'Usually early February'),
        E('Solar Astronomy & Space Physics REU', 'https://solar.physics.montana.edu/reu/',
          'Montana State University', None, 'Usually early February'),
        E('ASSURE', 'https://www.ssl.berkeley.edu/assure/', 'UC Berkeley Space Sciences Laboratory',
          'Encourages community college students.', 'Last deadline 21 Feb 2025'),
        E('ISWS REU', 'https://spaceweather.njit.edu/reu', 'New Jersey Institute of Technology',
          None, 'NSF funding covered 2022–2025; check for renewal'),
        E('PICASSO REU', 'https://picasso-reu.engin.umich.edu/', 'University of Michigan', None, 'Usually late January'),
        E('Astrophysics and Plasma Physics REU', 'https://gwac.wvu.edu/reu/research', 'West Virginia University'),
        E('Physics/JILA REU', 'https://www.colorado.edu/physics/research/research-experience-undergraduates-reu', 'CU Boulder',
          None, 'Usually early February'),
        E('TREND REU', 'https://trend.umd.edu/', 'University of Maryland'),
    ]),
    chips('Applying to REUs', [
        ('NSF ETAP portal', 'https://etap.nsf.gov/'),
        ('NSF directory of REU sites', 'https://www.nsf.gov/funding/initiatives/reu/search'),
    ]),
    entries('Internships at national labs, agencies and research centers', items=[
        E('NASA OSTEM Internships', 'https://www.nasa.gov/learning-resources/internship-programs/', None,
          'Search STEM Gateway for heliophysics projects. GPA ≥ 3.0.', 'Summer 2027 due 1 Mar 2027', us=True),
        E('CCMC / Space Weather Research Center internships', 'https://ccmc.gsfc.nasa.gov/support/SWREDI/internships.php'),
        E('DOE SULI at PPPL', 'https://science.osti.gov/wdts/suli/How-to-Apply', None,
          'The flagship undergraduate plasma physics internship.', 'Due 6 Jan 2027, 5 pm ET'),
        E('PFURO', 'https://www.pppl.gov/pfuro', None,
          'Plasma research at universities nationwide.', 'Usually ~1 March'),
        E('NSF SOARS', 'https://soars.ucar.edu/apply', None,
          'Up to four funded summers, with mentoring and conference travel.', 'Last cycle closed ~20 Jan', us=True),
        E('NESSI', 'https://edec.ucar.edu/students/nessi', 'NSF NCAR',
          'Includes the High Altitude Observatory (solar and space physics).', 'Due ~4 Jan 2027'),
        E('SIParCS', 'https://www.cisl.ucar.edu/outreach/internships', 'NSF NCAR',
          'High-performance computing.', 'Due ~19 Jan 2027'),
        E('International Space Weather Camp', 'https://www.uah.edu/cspar/iswc', None,
          '4 weeks in Huntsville and Germany; 8 U.S. + 8 German students.', 'Last deadline 8 Mar 2026'),
        E('NSO internships and Akamai', 'https://nso.edu/blog/summer-of-science-nso-undergraduate-internships/', None,
          'Akamai is for Hawaiʻi students.'),
        E('National labs and companies', None,
          'JHU Applied Physics Lab, Southwest Research Institute, Lockheed Martin Solar & Astrophysics Lab, Aerospace Corp., Los Alamos',
          None, 'Postings in fall'),
    ]),
    entries('Lab, agency and flight-hardware programs', items=[
        E('MIT Haystack Observatory REU', 'https://www.haystack.mit.edu/reu', None,
          'Ionosphere, radar and radio astronomy; stipend and housing.', 'Usually ~1 February', us=True),
        E('Naval Research Enterprise Internship Program (NREIP)', 'https://navalsteminterns.us/nreip/',
          'U.S. Navy labs, including the Naval Research Laboratory',
          "NRL's space science work includes the SOHO/LASCO coronagraph.", 'Applications in the fall'),
        E('AFRL Scholars Program', 'https://internships-fellowships.afresearchlab.com/programs/scholars', us=True),
        E('RockOn!', 'https://www.nasa.gov/wallops/stem/rock-on', None,
          'Build a sounding-rocket experiment in 7 days and launch it on day 8.', 'Registration closes 3 Feb 2027'),
        E('RockSat-C and RockSat-X', 'https://www.nasa.gov/nasa-rocksat-program', None,
          'Year-long student payload projects.', 'Proposals in the fall'),
        E('ESA student internships', 'https://www.esa.int/About_Us/Careers_at_ESA', None,
          'For students from ESA member and associate states.'),
    ]),
    entries('Summer schools open to undergraduates', items=[
        E('SHIELD Summer School', 'https://shielddrivecenter.com/shield-summer-school/', 'Boston University, June',
          'Open to advanced undergraduates; U.S. travel and housing funded.', 'Last deadline 15 Feb 2026'),
        E('Python in Heliophysics (PyHC) Summer School', 'https://pyhc.org/', None,
          'Offered in some years; recordings are online.'),
        E('ESA Academy Space Weather Training Course', 'https://www.esa.int/Education/ESA_Academy/Learn_the_fundamentals_of_space_weather_with_ESA',
          'Belgium, one week in March', 'For students from ESA member and associate states.'),
        E('PPPL Introduction to Fusion Energy and Plasma Physics course', 'https://suli.pppl.gov/2025/index.html', None,
          'Past lectures are online.'),
    ]),
    entries('Scholarships', items=[
        E('NOAA Hollings Scholarship', 'https://www.noaa.gov/office-education/hollings-scholarship', 'For sophomores',
          'Up to $9,500 a year for two years, plus a paid NOAA internship.', 'Due 31 Jan 2027', us=True),
        E('Goldwater Scholarship', 'https://goldwater.scholarsapply.org/', 'For sophomores and juniors',
          'Up to $7,500 a year. Requires a campus nomination.', 'Campus deadlines Oct–Nov'),
        E('NASA Space Grant', 'https://www.nasa.gov/learning-resources/national-space-grant-college-and-fellowship-project/',
          'For students at member universities'),
    ]),
    entries('Research during the school year', items=[
        E('Berkeley SSL undergraduate opportunities', 'https://www.ssl.berkeley.edu/students/undergraduate'),
        E('COFFIES undergraduate opportunities', 'https://coffies.stanford.edu/teams/reu'),
        E('ButterflAI', 'projects.html', None, "HelioHub's own remote research project."),
    ]),
]),

dict(id='graduate', group='Opportunities', title='Graduate', nav='Graduate',
     blocks=[
    entries('Fellowships and research funding', items=[
        E('NSF Graduate Research Fellowship (GRFP)', 'https://www.nsf.gov/funding/opportunities/grfp-nsf-graduate-research-fellowship-program/nsf26-526/solicitation',
          'Seniors and first-year grad students',
          'Second-year PhD students became ineligible in 2025. About 1,500 awards for 2027, down from ~2,500 '
          '([AIP FYI](https://www.aip.org/fyi/nsf-graduate-research-fellowships-expected-to-fall-next-year)).',
          'Usually late October', us=True),
        E('NASA FINESST', 'https://science.nasa.gov/researchers/solicitations/roses-2025/amendment-52-nasa-smd-graduate-student-research-solicitation-future-investigators-in-nasa-earth-and-space-science-and-technology/',
          'The student writes the proposal', 'Around $50,000 a year for up to 3 years.', 'Last due 14 Jul 2026'),
        E('HAO Newkirk Graduate Research Fellowship', 'https://www2.hao.ucar.edu/about/visitor-program/newkirk-fellowship',
          'International students eligible', "Funded 3–6 month visits to NCAR's High Altitude Observatory.",
          'Usually January–March'),
        E('DOE Office of Science Graduate Student Research (SCGSR)', 'https://science.osti.gov/wdts/scgsr/how-to-apply',
          'U.S. PhD candidates', 'Thesis research at a DOE national lab.', 'May and November'),
        E('DOE Computational Science Graduate Fellowship (CSGF)', 'https://www.krellinst.org/csgf/',
          'Seniors and first- and second-year grad students',
          'A strong fit for simulation-heavy plasma or space physics.', 'Usually mid-January', us=True),
        E('Hertz Fellowship', 'https://www.hertzfoundation.org/', 'Seniors and early grad students',
          'Up to 5 years of support.', 'Usually late October', us=True),
        E('NDSEG Fellowship', 'https://ndseg.sysplus.com/', 'At most 2 years of grad school completed',
          '$43,200 a year stipend; Space Physics is a listed discipline.', 'August–October', us=True),
        E('IMPRS for Solar System Science ("Solar System School")', 'https://www.mps.mpg.de/solar-system-school',
          'Max Planck Institute for Solar System Research, Germany',
          '3-year funded PhD; open to applicants from any country with an MSc.', 'Registration opens in May'),
        E('ESA Graduate Trainee Programme', 'https://www.esa.int/About_Us/Careers_at_ESA/Apply_now_to_the_ESA_Graduate_Trainee_Programme',
          "Final-year Master's students and recent graduates from ESA member states",
          'Includes Space Weather Office posts.', 'February'),
    ]),
    entries('Summer schools and research sprints', items=[
        E('NASA Heliophysics Summer School', 'https://heliophysics.ucar.edu/summer-school', None,
          'About 28 PhD students and early postdocs; travel paid.', 'Applications close ~31 Jan'),
        E('SHIELD Summer School', 'https://shielddrivecenter.com/shield-summer-school/', None, None, 'Mid-February'),
        E('Python in Heliophysics Summer School', 'https://pyhc.org/', None, 'Recorded sessions are online.'),
        E('Graduate Summer School in Plasma Physics', 'https://www.pppl.gov/', 'Princeton Plasma Physics Lab, one week', None, 'August'),
        E('Los Alamos Space Weather Summer School', 'https://www.lanl.gov/engage/collaboration/internships/summer-schools/space-weather',
          'PhD students', 'Two months on a research project with a lab mentor.', 'Check in winter'),
        E('Summer School Alpbach', 'https://www.summerschoolalpbach.at/', 'Austria',
          "Design space mission concepts in teams; for European master's and PhD students."),
        E('International School of Space Science', 'https://www.cifs-isss.org/', "L'Aquila, Italy"),
        E('Frontier Development Lab (FDL) Heliolab and Benchlab', 'https://fdl.ai/', None,
          'AI research sprints on heliophysics problems with NASA and industry.'),
        E('CU Boulder SWx TREC', 'https://www.colorado.edu/spaceweather/', None,
          'Graduate Space Weather Certificate; public data portal.'),
    ]),
    entries('Workshops that fund student travel', items=[
        E('SHINE', 'https://shinecon.org/', 'Solar, heliospheric and interplanetary physics', None, 'Student funding due early February'),
        E('CEDAR', 'https://cedarscience.org/', 'Upper atmosphere and ionosphere', None, 'Student travel support due mid-March'),
        E('GEM', 'https://gem.epss.ucla.edu/', 'Magnetosphere and geospace modeling', None, 'Covers part of the registration fee'),
        E('Space Weather Workshop', 'https://cpaess.ucar.edu/meetings/2026-space-weather-workshop-student-support',
          'Operational and research space weather', None, 'Student support due ~March'),
    ]),
    groups('PhD programs with heliophysics and space plasma groups', items=[
        ('West', 'UC Berkeley (Physics + [Space Sciences Lab](https://www.ssl.berkeley.edu/)); UCLA (Earth, Planetary & Space Sciences; Physics); '
                 'Stanford (Physics, Solar Observatories group); Caltech (Physics, Astronomy); University of Washington (Earth & Space Sciences); UC San Diego (Physics).'),
        ('Mountain', 'CU Boulder ([Astrophysical & Planetary Sciences](https://www.colorado.edu/aps), Physics, Aerospace; LASP); Montana State (Physics, solar group); University of Wyoming.'),
        ('Midwest and South', 'University of Michigan ([Climate & Space](https://clasp.engin.umich.edu/)); University of Minnesota; University of Iowa; UW–Madison (Physics, plasma); '
                              'UAH (Space Science, CSPAR); UT San Antonio + SwRI ([Space Physics program](https://grad.space.swri.edu/)); UT Dallas (Physics, space sciences); Rice.'),
        ('East', 'Boston University (Astronomy, Center for Space Physics); NJIT (Center for Solar-Terrestrial Research); University of New Hampshire (Space Science Center); '
                 'Princeton (Astrophysical Sciences, Program in Plasma Physics at PPPL); University of Maryland; Johns Hopkins; George Mason; Catholic University; '
                 'Virginia Tech (Space@VT); Dartmouth; University of Delaware; MIT (Physics, Plasma Science and Fusion Center); Columbia (Applied Physics, plasma).'),
    ]),
]),

dict(id='early-career', group='Opportunities', title='Postdoc and early career', nav='Postdoc and early career',
     blocks=[
    entries('Postdoctoral fellowships', items=[
        E('NASA Postdoctoral Program (NPP)', 'https://science.nasa.gov/NASA-Postdoc-Program', 'Open to international scientists',
          '1–3 years at NASA centers; $10,000 a year for travel.', '1 Mar, 1 Jul and 1 Nov'),
        E('NASA Jack Eddy Postdoctoral Fellowship', 'https://heliophysics.ucar.edu/jack-eddy', 'PhD no more than 3 years old at start',
          '2 years at a U.S. host of your choice.', 'Usually late January; none offered for 2025'),
        E('NSF AGS Postdoctoral Research Fellowship', 'https://www.nsf.gov/funding/opportunities/atmospheric-geospace-sciences-postdoctoral',
          'Within 3 years of PhD', 'Portable to any U.S. institution; $202,000 total.', 'Anytime'),
        E('NSF Astronomy & Astrophysics Postdoctoral Fellowship', 'https://www.nsf.gov/funding/opportunities/aapf-astronomy-astrophysics-postdoctoral-fellowships',
          None, None, 'Usually mid-October'),
        E('NCAR Advanced Study Program postdoc', 'https://asp.ucar.edu/', None, None, 'Usually early January'),
        E('Lab and university postdocs', None, 'LASP, SSL, SwRI, JHU APL, LMSAL, NRL, Los Alamos, PPPL and university groups',
          None, 'Mostly October–February'),
        E('ESA Research Fellowships in Space Science', 'https://www.esa.int/About_Us/Careers_at_ESA/Research_Fellowships_in_Space_Science_2027_applications_now_open',
          None, 'About 9–10 fellows a year.', 'Call opens late August'),
        E('Other international fellowships', None, None,
          'Marie Skłodowska-Curie Fellowships (EU), Humboldt Fellowships (Germany) and JSPS Fellowships (Japan).'),
    ]),
    entries('Research funding and team science', items=[
        E('NASA ROSES', 'https://science.nasa.gov/roses/', 'Heliophysics programs are in Appendix B',
          'Releases moved from February to July starting in 2025.',
          'Spaceflight Science Foundations due 5 Feb 2027; Low-Cost Access to Space due 16 Mar 2027'),
        E('NSF Geosciences (GEO Core, NSF 26-516)', 'https://www.nsf.gov/funding/opportunities/geo-core-geosciences-research-atmospheric-geospace-earth-ocean/nsf26-516/solicitation',
          None, 'NSF Physics also funds plasma physics; NSF CAREER supports junior faculty.'),
        E('DOE Office of Science, Fusion Energy Sciences'),
        E('ISSI International Teams', 'https://www.issibern.ch/category/call-for-proposals', None,
          'Teams of up to 15 meet in Bern or Beijing with local costs covered.', 'Next call due January 2027'),
        E('ISSI Johannes Geiss Fellowship', 'https://www.issibern.ch/category/johannes-geiss-fellowship', 'Established scientists',
          'Up to 6 months in Bern.', 'Call opens each September'),
    ]),
    entries('Job boards and mailing lists', items=[
        E('SolarNews', 'https://solarnews.aas.org/', None, 'Weekly; solar jobs, PhD openings and meetings.'),
        E('CEDAR email list', 'https://mailman.ucar.edu/mailman/listinfo/cedar_email', 'Plus the GEM and SHINE lists'),
        E('AAS Job Register', 'https://jobregister.aas.org/'),
        E('AGU Career Center', 'https://findajob.agu.org/'),
    ]),
    chips('More job boards', [
        ('Physics Today Jobs', 'https://jobs.physicstoday.org/'), ('UCAR careers', 'https://www.ucar.edu/opportunities'),
        ('USAJOBS (NASA, NOAA, NRL civil service)', 'https://www.usajobs.gov/'), ('ESA careers', 'https://www.esa.int/About_Us/Careers_at_ESA'),
    ]),
    entries('Awards and prizes', items=[
        E('Outstanding Student Presentation Award (OSPA)', None, 'AGU'),
        E('Fred L. Scarf Award', 'https://www.agu.org/honors/scarf', 'AGU',
          'Best dissertation in solar-planetary science; $1,000.', 'Nominations Jan–Mar'),
        E('Basu Early Career Awards (U.S. and International)', 'https://www.agu.org/honors/basu-early-career-international',
          'AGU', None, 'Nominations Jan–Mar'),
        E('Karen Harvey Prize', 'https://aas.org/subjects/spd', 'AAS Solar Physics Division', 'For early-career solar physicists.'),
        E('George Ellery Hale Prize', None, 'AAS Solar Physics Division'),
        E('SPD Popular Media Awards', None, None, 'Includes a student category; $500.'),
        E('SPD student poster contest'),
        E('Marshall N. Rosenbluth Thesis Award', 'https://www.aps.org/funding-recognition/award/marshall-rosenbluth',
          'APS Division of Plasma Physics', 'Best plasma physics PhD thesis of the last 2 years; $2,000 and an invited talk.'),
        E('Thomas H. Stix Award and John Dawson Award', None, 'APS Division of Plasma Physics'),
        E('Zeldovich Medals', None, 'COSPAR', 'For young scientists.'),
        E('CEDAR Early Career Prize Lecture, GEM Student-Chosen Speaker'),
    ]),
]),

dict(id='conferences', group='Resources', title='Conferences and workshops', nav='Conferences',
     blocks=[
    entries('Meetings', items=[
        E('AGU Annual Meeting', 'https://www.agu.org/annual-meeting', None,
          'The Space Physics & Aeronomy section is the main heliophysics home.',
          'AGU27: 13–17 Dec 2027, Washington DC. Abstracts early August'),
        E('Heliophysics Summit (formerly TESS)', 'https://aas.org/meetings/heliophysics-2027', None,
          'Every three years.', '23–27 Aug 2027, Denver'),
        E('AAS Solar Physics Division meeting', 'https://spd.aas.org/meetings', None, None, 'Abstracts in spring'),
        E('AAS winter meeting', 'https://aas.org/', None, 'Undergraduate-friendly.', 'AAS 249: January 2027, Salt Lake City'),
        E('SHINE', 'https://shinecon.org/', None, 'Has a Student Day.', 'Summer. Student funding early February'),
        E('CEDAR', 'https://cedarscience.org/', None, 'Ionosphere and thermosphere; has a Student Day.', 'June. Student travel mid-March'),
        E('GEM', 'https://gem.epss.ucla.edu/', None, 'Magnetosphere; student tutorials.', 'June'),
        E('Space Weather Workshop', 'https://cpaess.ucar.edu/', None, 'Research-to-operations space weather.', 'Spring, Boulder area'),
        E('APS Division of Plasma Physics (DPP)', 'https://engage.aps.org/dpp/meetings/annual-meeting', None,
          'Student Day; undergraduates can present internship work.', '15–18 Nov 2027, Louisville. Abstracts late July'),
        E('EGU General Assembly', 'https://meetingorganizer.copernicus.org/EGU27/sessionprogramme/pg-selection', None,
          None, '4–9 Apr 2027, Vienna + online. Abstracts due 12 Jan 2027'),
        E('European Space Weather Week', 'https://esww.eu/', None, None, 'November. Orals ~May, posters ~September'),
        E('COSPAR Scientific Assembly', 'https://cosparhq.cnes.fr/', None, 'Every two years.', 'Next in 2028'),
        E('AMS Annual Meeting', 'https://annual.ametsoc.org/', None, 'Includes a Conference on Space Weather.', 'January'),
        E('Smaller topical meetings', None, None,
          'Chapman Conferences (AGU), Hinode/IRIS, Solar Wind, SDO and Parker Solar Probe science meetings, '
          'IAU symposia, ISSI workshops, AOGS (Asia) and URSI.', 'Watch SolarNews and the CEDAR list'),
        E('SOHO meetings calendar', 'https://soho.nascom.nasa.gov/community/meetings/'),
    ]),
]),

dict(id='communities', group='Resources', title='Associations and communities', nav='Associations and communities',
     blocks=[
    entries('Professional societies and divisions', items=[
        E('AGU Space Physics & Aeronomy (SPA) section', 'https://connect.agu.org/spa'),
        E('AAS Solar Physics Division (SPD)', 'https://spd.aas.org/'),
        E('APS Division of Plasma Physics (DPP)', 'https://engage.aps.org/dpp'),
        E('AAS Laboratory Astrophysics Division', None, None, 'Bridges lab plasma and solar/space observations.'),
        E('EGU Solar-Terrestrial Sciences division'),
        E('COSPAR', 'https://cosparhq.cnes.fr/', 'International space research'),
        E('IAU Division E: Sun and Heliosphere', 'https://iauarchive.eso.org/science/scientific_bodies/divisions/E/',
          None, 'Membership usually comes after the PhD.'),
        E('SCOSTEP', None, 'International solar-terrestrial physics programs'),
        E('IAGA and URSI', None, 'Geomagnetism, aeronomy and ionospheric radio science'),
        E('ESWAN (European Space Weather and Space Climate Association)', 'https://eswan.aeronomie.be/', None,
          'Organizes European Space Weather Week.'),
        E('UK communities: RAS, UKSP and MIST'),
        E('American Meteorological Society, Space Weather committee'),
    ]),
    entries('Research collaborations and community networks', items=[
        E('COSPAR ISWAT', 'https://iswat-cospar.org/', 'International Space Weather Action Teams',
          'Anyone committed to active participation can join or start a team.'),
        E('NASA DRIVE Science Centers', 'https://science.nasa.gov/heliophysics/dsc', None,
          '[COFFIES](https://coffies.stanford.edu/) (Stanford; the Sun\'s interior and solar cycle), SHIELD (Boston University; the heliosphere\'s boundary) '
          'and the Center for Geospace Storms (JHU APL).'),
        E('Python in Heliophysics Community (PyHC)', 'https://pyhc.org/', None, 'Bi-monthly community meetings.'),
        E('SunPy Project', 'https://sunpy.org/', None, 'Mentoring for new contributors.'),
        E('Community student representatives', None, 'SHINE, CEDAR and GEM', 'They run Student Days and student mailing lists.'),
    ]),
    chips('Identity and affinity networks', items=[
        ('Society of Physics Students and Sigma Pi Sigma', 'https://www.spsnational.org/'),
        ('National Society of Black Physicists (NSBP)', 'https://nsbp.org/'),
        ('SACNAS', 'https://www.sacnas.org/'),
        ('Society of Hispanic Professional Engineers (SHPE)', 'https://shpe.org/'),
        ('oSTEM', 'https://ostem.org/'),
        ('Women+ in Plasma Physics (APS DPP)', None),
        ('AAS committees on the status of women, minorities and LGBTIQ+ equality', None),
        ("AGU's student and early-career programs", None),
    ]),
]),

dict(id='data', group='Resources', title='Data, space weather and missions', nav='Data and missions',
     blocks=[
    entries('Archives and data services', items=[
        E('Heliophysics Data Portal', 'https://heliophysicsdata.gsfc.nasa.gov/', None,
          'Search datasets by time, region and spacecraft.'),
        E('Heliophysics Digital Resource Library (HDRL)', 'https://hdrl.gsfc.nasa.gov/', 'Best for finding data and large-volume analysis',
          'Includes HelioCloud: cloud computing next to the data.'),
        E('Space Physics Data Facility (SPDF)', 'https://spdf.gsfc.nasa.gov/', 'Best for solar wind, magnetosphere and time-series work',
          '[CDAWeb](https://cdaweb.gsfc.nasa.gov/) (in-situ data), [OMNIWeb](https://omniweb.gsfc.nasa.gov/) '
          '(solar wind at Earth, geomagnetic indices) and [SSCWeb](https://sscweb.gsfc.nasa.gov/) (orbits).'),
        E('HAPI (Heliophysics API)', 'https://cdaweb.gsfc.nasa.gov/hapi', 'Best for scripted, reproducible data access'),
        E('Solar Data Analysis Center (SDAC)', 'https://umbra.nascom.nasa.gov/', 'Best for solar images and spectra'),
        E('Virtual Solar Observatory (VSO)', 'https://sdac.virtualsolar.org/', 'Best for solar data from many missions at once',
          "Built into SunPy's Fido."),
        E('JSOC', 'http://jsoc.stanford.edu/', 'Best for helioseismology, magnetic fields and coronal imaging',
          'Full-resolution SDO/HMI and AIA data.'),
        E('Helioviewer', 'https://helioviewer.org/', 'Best for quick looks and outreach',
          'Desktop version: [JHelioviewer](https://www.jhelioviewer.org/).'),
        E('Heliophysics Event Knowledgebase (HEK)', 'https://www.lmsal.com/hek/', 'Best for building event lists'),
        E('SolarMonitor', 'https://solarmonitor.org/', 'Best for daily context'),
        E('Solar Orbiter Archive (SOAR)', 'https://soar.esac.esa.int/'),
        E('NSO data', 'https://nso.edu/', 'Best for ground-based solar observations', 'GONG and DKIST data.'),
        E('Kyoto World Data Center for Geomagnetism', 'https://wdc.kugi.kyoto-u.ac.jp/', 'Best for storm studies',
          'Dst and AE indices.'),
        E('SuperMAG', 'https://supermag.jhuapl.edu/', 'Best for ground-level geomagnetic response',
          'See also [INTERMAGNET](https://intermagnet.org/).'),
        E('SuperDARN', 'https://superdarn.org/', 'Best for the ionosphere and upper atmosphere',
          'The CEDAR database is [Madrigal](http://cedar.openmadrigal.org/).'),
    ]),
    entries('Space weather forecasts and services', items=[
        E('NOAA Space Weather Prediction Center', 'https://www.swpc.noaa.gov/', None,
          'Official U.S. forecasts and real-time solar wind from L1.'),
        E('NASA Community Coordinated Modeling Center (CCMC)', 'https://ccmc.gsfc.nasa.gov/', None,
          'Run community models on request; hosts the DONKI event database.'),
        E('ESA Space Weather Service Network', 'https://swe.ssa.esa.int/'),
        E('SIDC / Royal Observatory of Belgium', 'https://www.sidc.be/', None,
          'Home of the international sunspot number ([SILSO](https://www.sidc.be/SILSO/)).'),
        E('International Space Environment Service (ISES)', 'https://www.spaceweather.org/'),
        E('Australian Space Weather Forecasting Centre', 'https://www.sws.bom.gov.au/', None, 'HF radio propagation tools.'),
        E('UK Met Office Space Weather Operations Centre', 'https://www.metoffice.gov.uk/weather/specialist-forecasts/space-weather'),
        E('NICT Space Weather Forecasting Center', 'https://swc.nict.go.jp/en/', 'Japan'),
        E('Space Weather Canada', 'https://www.spaceweather.gc.ca/'),
        E('GFZ Potsdam Kp index', 'https://www.gfz-potsdam.de/kp-index', None, 'The official home of the Kp index.'),
        E('CU Boulder Space Weather Data Portal', 'https://www.colorado.edu/spaceweather/', None,
          'Browse datasets without downloading them.'),
    ]),
    entries('Event catalogs and solar cycle forecasts', items=[
        E('SOHO/LASCO CME Catalog', 'https://cdaw.gsfc.nasa.gov/CME_list/', None,
          'Every CME identified by eye since 1996, with measured speeds.'),
        E('CACTus', 'https://www.sidc.be/cactus/', None, 'Automatically detected CMEs.'),
        E('SEEDS', 'http://spaceweather.gmu.edu/seeds/', None, 'Automatically detected CMEs.'),
        E('Richardson & Cane ICME list', 'https://izw1.caltech.edu/ACE/ASC/DATA/level3/icmetable2.htm', None,
          'Interplanetary CMEs reaching Earth since 1996.'),
        E('HELIO4CAST ICMECAT', 'https://helioforecast.space/', None, 'Interplanetary CMEs seen by many spacecraft.'),
        E('NOAA Solar Cycle Progression', 'https://www.swpc.noaa.gov/products/solar-cycle-progression', None,
          'Observed sunspot number against the official prediction.'),
        E('NASA Marshall Solar Cycle Forecast', 'https://www.nasa.gov/solar-cycle-progression-and-forecast/', None,
          'Monthly forecasts with percentile bounds.'),
    ]),
    entries('Ground-based solar observatories', items=[
        E('Big Bear Solar Observatory', 'https://bbso.njit.edu/', 'NJIT, California', '1.6 m Goode Solar Telescope.'),
        E('Mauna Loa Solar Observatory', None, 'NCAR High Altitude Observatory, Hawaiʻi',
          'The K-Cor coronagraph images the corona every 15 seconds.'),
        E('Wilcox Solar Observatory', 'http://wso.stanford.edu/', 'Stanford',
          "Decades of daily measurements of the Sun's large-scale and polar fields."),
        E('More observatories', None, None,
          'NSF DKIST and the GONG network (see NSO data); in Europe, the Swedish 1-m Solar Telescope (La Palma), GREGOR (Tenerife) and Kanzelhöhe Observatory (Austria); in radio, EOVSA (NJIT) and LOFAR.'),
    ]),
    groups('Current and recent missions to know', items=[
        ('Sun', 'SDO, SOHO, STEREO-A, Hinode, IRIS, Solar Orbiter (ESA/NASA), PUNCH, Aditya-L1 (ISRO), Proba-3 (ESA), and ground-based DKIST and GONG.'),
        ('Inner heliosphere and solar wind', 'Parker Solar Probe, Wind, ACE, DSCOVR, SWFO-L1.'),
        ('Outer heliosphere', 'IMAP, IBEX, Voyager 1 and 2.'),
        ('Magnetosphere and upper atmosphere', 'MMS, THEMIS/ARTEMIS, GOLD, GOES-R series.'),
    ]),
]),

dict(id='software', group='Resources', title='Software and modeling tools', nav='Software',
     blocks=[
    entries('Data analysis in Python', items=[
        E('pyhc-core', 'https://pypi.org/project/pyhc-core/', None,
          '`pip install pyhc-core` installs hapiclient, PlasmaPy, pysat, pySPEDAS, SpacePy and SunPy.'),
        E('SunPy', 'https://sunpy.org/', None, 'Solar data search (Fido), maps and solar coordinates.'),
        E('SunPy affiliated packages', None, None,
          'aiapy (SDO/AIA calibration), sunkit-image, sunkit-magex (field extrapolation), ndcube, drms (JSOC access).'),
        E('pySPEDAS', 'https://github.com/spedas/pyspedas', None,
          'In-situ data from MMS, THEMIS, Parker Solar Probe, Solar Orbiter, Wind, ACE and more.'),
        E('SpacePy', 'https://spacepy.github.io/', None, 'Magnetospheric coordinates and models, radiation belts, CDF files.'),
        E('pysat', 'https://github.com/pysat/pysat', None, 'Ionospheric satellite and radar data.'),
        E('PlasmaPy', 'https://www.plasmapy.org/', None, 'Plasma parameters and dispersion relations; good for coursework.'),
        E('hapiclient', 'https://github.com/hapi-server/client-python'),
        E('Kamodo', 'https://github.com/nasa/Kamodo', None, 'Uniform access to CCMC model output.'),
        E('Astropy', 'https://www.astropy.org/', None, 'The foundation under SunPy.'),
        E('ChiantiPy and fiasco', None, None, 'The CHIANTI atomic database for hot-plasma spectra.'),
        E('SolarSoft (IDL)', None, None, 'Legacy library still used by many mission teams.'),
    ]),
    entries('Other data tools', items=[
        E('Autoplot', 'https://autoplot.org/', None, 'Linked directly from CDAWeb.'),
        E('SPEDAS (IDL)', None, None, 'The IDL original of pySPEDAS.'),
        E('CDF library', 'https://cdf.gsfc.nasa.gov/', None, 'The format most in-situ heliophysics data use.'),
        E('SuperSID software', 'https://github.com/sberl/supersid'),
    ]),
    groups('Simulation and modeling codes', items=[
        ('Global heliosphere and space weather', 'Space Weather Modeling Framework (SWMF) and BATS-R-US (University of Michigan); MAS and CORHEL (Predictive Science); WSA–ENLIL; EUHFORIA (Europe); MAGE (Center for Geospace Storms).'),
        ('Solar atmosphere and interior', 'MURaM and Bifrost (radiative MHD); Dedalus (spectral PDE solver used for convection and dynamo problems).'),
        ('General MHD', 'Athena++ and AthenaK, PLUTO, FLASH.'),
        ('Kinetic plasma (particle-in-cell, Vlasov)', 'VPIC, WarpX, Smilei, OSIRIS, Gkeyll, iPIC3D.'),
        ('Upper atmosphere', 'TIE-GCM and WACCM-X (NCAR), GITM (Michigan), SAMI3.'),
    ]),
    entries('Machine learning', items=[
        E('ML-Helio and GEM machine learning focus groups'),
        E('SDO ML dataset and SWAN-SF', None, None, 'SWAN-SF is for flare prediction.'),
    ]),
]),

dict(id='learning', group='Resources', title='Learning resources', nav='Learning',
     blocks=[
    entries('Free courses, books and lecture series', items=[
        E('Principles of Heliophysics', 'https://arxiv.org/abs/1910.14022', 'Schrijver et al.', 'Free on arXiv.'),
        E('NASA Heliophysics Summer School lecture library', 'https://heliophysics.ucar.edu/', None,
          '20 years of recorded lectures.'),
        E('PPPL Introduction to Fusion Energy and Plasma Physics course', 'https://suli.pppl.gov/2025/index.html'),
        E('Living Reviews in Solar Physics', 'https://link.springer.com/journal/41116', None,
          'Free, updated reviews on nearly every solar topic.'),
        E("Richard Fitzpatrick's lecture notes", 'https://farside.ph.utexas.edu/', None,
          'Plasma physics and classical electrodynamics.'),
        E('MIT OpenCourseWare plasma physics courses', 'https://ocw.mit.edu/'),
        E('ESA Academy', 'https://www.esa.int/Education/ESA_Academy', None, 'Space weather and mission design courses.'),
        E('CCMC Space Weather REDI training materials', 'https://ccmc.gsfc.nasa.gov/'),
        E('PyHC and SunPy tutorials', 'https://pyhc.org/'),
        E('The Sun, the Earth, and Near-Earth Space', None, 'Jack Eddy', 'Free NASA book; non-technical.'),
    ]),
    entries('Textbooks by level', items=[
        E('Introduction to Space Physics', None, 'M. Kivelson and C. Russell (eds.)', tag='Introductory'),
        E('Space Physics: An Introduction', None, 'C. Russell, J. Luhmann and R. Strangeway', 'Undergraduate-friendly.', tag='Introductory'),
        E('The Sun: An Introduction', None, 'M. Stix', tag='Introductory'),
        E('The Solar Corona', None, 'L. Golub and J. Pasachoff', tag='Introductory'),
        E('Physics of the Space Environment', None, 'T. Gombosi', tag='Intermediate'),
        E('Basic Space Plasma Physics', None, 'W. Baumjohann and R. Treumann', tag='Intermediate'),
        E('Space Physics', None, 'M.-B. Kallenrode', tag='Intermediate'),
        E('Heliophysics, volumes I–V', None, 'C. Schrijver, G. Siscoe et al. (eds.)', 'The NASA Heliophysics Summer School series.', tag='Intermediate'),
        E('Introduction to Plasma Physics and Controlled Fusion', None, 'F. Chen', 'The standard first plasma text.', tag='Plasma core'),
        E('Introduction to Plasma Physics: With Space, Laboratory and Astrophysical Applications', None, 'D. Gurnett and A. Bhattacharjee',
          'Space-oriented.', tag='Plasma core'),
        E('Fundamentals of Plasma Physics; Introduction to Plasma Physics', None, 'P. Bellan; R. Goldston and P. Rutherford', tag='Plasma core'),
        E('Magnetohydrodynamics of the Sun', None, 'E. Priest', 'The solar MHD reference.', tag='Advanced'),
        E('Physics of the Solar Corona', None, 'M. Aschwanden', tag='Advanced'),
        E('Plasma Physics for Astrophysics; Modern Classical Physics (plasma chapters)', None, 'R. Kulsrud; K. Thorne and R. Blandford', tag='Advanced'),
        E('Magnetic Reconnection: MHD Theory and Applications', None, 'E. Priest and T. Forbes', tag='Advanced'),
    ]),
    entries('Foundational papers to read', items=[
        E('Description of a Singular Appearance seen in the Sun on September 1, 1859', ADS + '1859MNRAS..20...13C', 'R. Carrington, MNRAS 20, 13 (1859)', 'The first recorded solar flare.'),
        E('On the probable existence of a magnetic field in sun-spots', ADS + '1908ApJ....28..315H', 'G. E. Hale, ApJ 28, 315 (1908)',
          'The first magnetic field measured beyond Earth.'),
        E('Existence of Electromagnetic-Hydrodynamic Waves', ADS + '1942Natur.150..405A', 'H. Alfvén, Nature 150, 405 (1942)', 'The birth of MHD waves.'),
        E('Dynamics of the Interplanetary Gas and Magnetic Fields', ADS + '1958ApJ...128..664P', 'E. N. Parker, ApJ 128, 664 (1958)',
          'Predicts the supersonic solar wind and the spiral interplanetary field.'),
        E('Interplanetary Magnetic Field and the Auroral Zones', ADS + '1961PhRvL...6...47D', 'J. W. Dungey, Phys. Rev. Lett. 6, 47 (1961)', 'Reconnection-driven magnetospheric convection.'),
        E("The Topology of the Sun's Magnetic Field and the 22-Year Cycle", ADS + '1961ApJ...133..572B', 'H. W. Babcock, ApJ 133, 572 (1961)', 'A foundational solar dynamo model.'),
        E('A Magneto-Kinematic Model of the Solar Cycle', ADS + '1969ApJ...156....1L', 'R. B. Leighton, ApJ 156, 1 (1969)',
          'With Babcock, gives the Babcock–Leighton mechanism.'),
        E('Magnetic Reconnection', ADS + '2010RvMP...82..603Y', 'M. Yamada, R. Kulsrud and H. Ji, Rev. Mod. Phys. 82, 603 (2010)',
          'Links lab, space and astrophysical reconnection.'),
        E('The Solar Wind as a Turbulence Laboratory', ADS + '2013LRSP...10....2B', 'R. Bruno and V. Carbone, Living Rev. Solar Phys. 10, 2 (2013)'),
        E('The Solar Probe Plus Mission', ADS + '2016SSRv..204....7F', 'N. Fox et al., Space Sci. Rev. 204, 7 (2016)',
          "Read with [The Solar Orbiter Mission](" + ADS + "2020A%26A...642A...1M) (D. Müller et al., A&A 642, A1, 2020)."),
        E('Dynamo Models of the Solar Cycle', ADS + '2020LRSP...17....4C', 'P. Charbonneau, Living Rev. Solar Phys. 17, 4 (2020)'),
        E('The Next Decade of Discovery in Solar and Space Physics', 'https://www.nationalacademies.org/read/27938', 'National Academies (2025)',
          'The 2024–2033 decadal survey that sets U.S. priorities.'),
    ]),
    chips('Finding papers', [
        ('NASA ADS', 'https://ui.adsabs.harvard.edu/'),
        ('arXiv astro-ph.SR (solar and stellar)', 'https://arxiv.org/list/astro-ph.SR/new'),
        ('arXiv physics.space-ph (space physics)', 'https://arxiv.org/list/physics.space-ph/new'),
        ('arXiv physics.plasm-ph (plasma physics)', 'https://arxiv.org/list/physics.plasm-ph/new'),
    ]),
    entries('Online seminar series', items=[
        E('NASA Goddard Heliophysics Science Division Seminar', 'https://science.gsfc.nasa.gov/670/seminar', 'Weekly on Wednesdays'),
        E('ESA Heliophysics Seminars', 'https://www.cosmos.esa.int/web/esa-heliophysics/heliophysicsseminars', 'Every 14 days'),
        E('SHIELD Webinars', 'https://shielddrivecenter.com/shield-webinars/', 'Recorded', 'Space physicists on their career paths.'),
        E('CPAESS Discovery Seminars', 'https://cpaess.ucar.edu/', 'Recorded', 'Public-level talks.'),
        E('INPE Online Seminars on Heliophysics and Space Geophysics', 'https://www.gov.br/inpe/en/area-knowledge/postgraduate/ges/seminarios-online',
          'Brazil, recorded'),
        E('UNH Space Science Seminar Series', 'https://eos.unh.edu/space-science-center/outreach/space-science-seminar-series', 'Recorded'),
    ]),
    entries('Popular books, blogs and accessible reviews', items=[
        E("The Sun: Beginner's Guide to Our Local Star", None, 'Ryan French (2023)'),
        E('Astrobites', 'https://astrobites.org/', 'Run by graduate students',
          'Daily paper summaries, plus guides on graduate applications.'),
        E('The Solar Cycle', ADS + '2015LRSP...12....4H', 'D. Hathaway, Living Rev. Solar Phys. 12, 4 (2015)',
          'Free review of sunspot cycle observations and prediction.'),
        E('Solar Cycle Prediction: Challenges, Progress, and Future Perspectives', 'https://arxiv.org/abs/2604.16183', 'B. B. Karak (2026)'),
    ]),
]),

dict(id='news', group='Resources', title='Journals, newsletters and news', nav='Journals and news',
     blocks=[
    entries('Journals', items=[
        E('JGR: Space Physics', None, None, 'The main journal for magnetospheric, heliospheric and upper-atmosphere physics.'),
        E('Space Weather'),
        E('Geophysical Research Letters'),
        E('The Astrophysical Journal (ApJ, ApJL, ApJS)'),
        E('Astronomy & Astrophysics'),
        E('Solar Physics'),
        E('Living Reviews in Solar Physics', 'https://link.springer.com/journal/41116', None, 'Free.'),
        E('Space Science Reviews', None, None, 'Mission and instrument papers.'),
        E('Journal of Space Weather and Space Climate', None, None, 'Open access.'),
        E('Annales Geophysicae', None, None, 'Open access.'),
        E('Frontiers in Astronomy and Space Sciences', None, None, 'Open access.'),
        E('Advances in Space Research'),
        E('Physics of Plasmas'),
        E('Journal of Plasma Physics'),
        E('Reviews of Modern Plasma Physics'),
        E('Nature Astronomy, Nature Physics'),
    ]),
    entries('Newsletters and mailing lists', items=[
        E('SolarNews', 'https://solarnews.aas.org/', None, 'Weekly.'),
        E('AGU SPA newsletter and email lists', 'https://connect.agu.org/spa'),
        E('CEDAR email list', 'https://mailman.ucar.edu/mailman/listinfo/cedar_email', 'Plus the GEM and SHINE lists'),
        E('PyHC and SunPy mailing lists and chat channels', 'https://pyhc.org/'),
        E('UKSP Nuggets and CESRA Nuggets', None, None, 'Short monthly research summaries.'),
        E('NASA "The Sun Spot" blog', 'https://science.nasa.gov/'),
    ]),
    entries('News and real-time space weather', items=[
        E('NOAA Space Weather Prediction Center', 'https://www.swpc.noaa.gov/', None, 'Official alerts and the 3-day forecast.'),
        E('SpaceWeatherLive', 'https://www.spaceweatherlive.com/', None, 'See also [Spaceweather.com](https://www.spaceweather.com/).'),
        E('NASA Heliophysics', 'https://science.nasa.gov/heliophysics/', None, 'European counterpart: [ESA Space Weather](https://swe.ssa.esa.int/).'),
        E('Eos', 'https://eos.org/', "AGU's news magazine"),
        E('AAS Nova', 'https://aasnova.org/', 'Research highlights from AAS journals'),
    ]),
    entries('Websites run by individual scientists and enthusiasts', items=[
        E('Space Weather Woman', 'https://spaceweatherwoman.com/', 'Dr. Tamitha Skov, space weather forecaster',
          'Forecast videos on YouTube and as a podcast.'),
        E('The Sun Today', 'https://www.thesuntoday.org/', 'C. Alex Young (NASA Goddard)'),
        E('Solar Cycle Science', 'https://www.solarcyclescience.com/', 'Lisa Upton and David Hathaway'),
        E('HELIO4CAST', 'https://helioforecast.space/', 'Christian Möstl and colleagues'),
        E("Leif Svalgaard's research archive", 'https://www.leif.org/research/', 'Leif Svalgaard (Stanford, 1942–2025)',
          'The work behind the recalibrated sunspot number.'),
        E('SolarHam', 'https://www.solarham.com/', 'Kevin Gibeau (VE3EN), radio amateur', 'On an extended break since March 2025.'),
        E('Ryan French on Space.com', 'https://www.space.com/author/ryan-french'),
        E('AstroBetter', 'https://www.astrobetter.com/', None, 'Career, productivity and software advice.'),
    ]),
    chips('News outlets that cover heliophysics', items=[
        ('Space.com', 'https://www.space.com/'), ('EarthSky', 'https://earthsky.org/'), ('Live Science', 'https://www.livescience.com/'),
        ('Universe Today', 'https://www.universetoday.com/'), ('Phys.org', 'https://phys.org/'), ('Quanta Magazine', 'https://www.quantamagazine.org/'),
        ('Physics World', 'https://physicsworld.com/'), ('Physics Today', 'https://physicstoday.aip.org/'), ('Science News', 'https://www.sciencenews.org/'),
        ('Sky & Telescope', 'https://skyandtelescope.org/'), ('New Scientist', 'https://www.newscientist.com/'),
    ]),
    entries('Science policy and funding news', items=[
        E('SpacePolicyOnline.com', 'https://spacepolicyonline.com/', None, 'Line-by-line coverage of NASA budgets.'),
        E('AIP FYI', 'https://www.aip.org/fyi', None, 'NSF, NASA and DOE budgets and fellowship changes.'),
        E('The Planetary Society space policy', 'https://www.planetary.org/space-policy', None,
          'The final FY2026 bill gave NASA $24.44 billion and NASA Science $7.25 billion.'),
        E('The Bridge', 'https://thebridge.agu.org/', "AGU's policy blog"),
        E('NASA Watch', 'https://nasawatch.com/'),
    ]),
]),

dict(id='citizen-science', group='Resources', title='Citizen science and outreach', nav='Citizen science',
     blocks=[
    entries('Projects', items=[
        E('NASA citizen science projects', 'https://science.nasa.gov/citizen-science/', None, 'Most are open worldwide.'),
        E('Do NASA Science email list', 'mailto:do-nasa-science-join@lists.nasa.gov?subject=Subscribe', None,
          'Email with "Subscribe" as the subject.'),
        E('Aurorasaurus', 'https://www.aurorasaurus.org/', 'You need: your eyes and a phone', 'Report aurora sightings.'),
        E('HamSCI', 'https://hamsci.org/', 'You need: an amateur radio license and station', 'Study the ionosphere with amateur radio.'),
        E('Radio JOVE', 'https://radiojove.gsfc.nasa.gov/', 'You need: a low-cost kit, or remote telescopes online',
          'Record solar and Jovian radio bursts.'),
        E('Sungrazer Project', 'https://sungrazer.nrl.navy.mil/', 'You need: a laptop', 'Discover comets in SOHO and STEREO images.'),
        E('Solar Jet Hunter', 'https://www.zooniverse.org/projects/sophiemou/solar-jet-hunter', 'You need: a laptop', 'Find solar jets in SDO images.'),
        E('Zooniverse solar and space projects', 'https://www.zooniverse.org/', 'You need: a laptop'),
        E('e-CALLISTO', 'https://www.e-callisto.org/', 'You need: a radio receiver and antenna', 'A worldwide network of solar radio spectrometers.'),
        E('Eclipse projects (Citizen CATE, Eclipse Megamovie)', None, 'You need: a telescope and camera, often loaned',
          'Coronal imaging during total solar eclipses.'),
    ]),
    entries('Amateur solar and ionospheric observing', items=[
        E('AAVSO Solar Section', 'https://www.aavso.org/solar', None,
          'Daily sunspot counts since 1944, plus VLF monitoring of sudden ionospheric disturbances.'),
        E('Stanford Solar Center SuperSID monitors', 'https://solar-center.stanford.edu/sid', None,
          'Low-cost VLF receivers that detect flares through their effect on the ionosphere.'),
        E('Stanford Solar Center educator resources', 'https://solar-center.stanford.edu/teachers'),
        E('HamSCI Personal Space Weather Station', 'https://hamsci.org/', None,
          'A distributed, ground-based space weather network run by radio amateurs.'),
    ]),
]),
]



# ---------------------------------------------------------------- rendering
def md(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<![\w*])\*([^*]+)\*(?![\w*])', r'<em>\1</em>', s)
    s = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', lambda m: f'<a href="{m.group(2).replace("&amp;", "&").replace("&", "&amp;")}">{m.group(1)}</a>', s)
    return s

def plain(s):
    return re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', s or '').replace('`', '').replace('*', '')

def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')

def search_text(*parts):
    return html.escape(' '.join(plain(p) for p in parts if p).lower(), quote=True)

CLOCK = ('<svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="6.25"/>'
         '<path d="M8 4.75V8l2.25 1.5"/></svg>')

def bare(s):
    """Card descriptions end without a full stop."""
    return s[:-1] if s.endswith('.') else s

def render_entry(e):
    """One listing as a card. A linked title stretches over the whole card (see .entry-title::after in style.css)."""
    title = html.escape(e['name'], quote=False)
    if e['url']:
        title = f'<a class="entry-title" href="{html.escape(e["url"])}">{title}</a><span class="entry-arrow" aria-hidden="true">↗</span>'
    else:
        title = f'<span class="entry-title">{title}</span>'
    badges = ''
    if e['tag']: badges += f'<span class="badge">{html.escape(e["tag"])}</span>'
    if e['us']: badges += '<span class="badge badge-us" title="U.S. citizens, nationals or permanent residents">U.S. only</span>'
    linked = ' is-link' if e['url'] else ''
    out = [f'<li class="entry{linked}" data-s="{search_text(e["name"], e["meta"], e["desc"], e["when"], e["tag"], "us only" if e["us"] else "")}">',
           f'  <h4>{title}</h4>']
    if badges: out.append(f'  <p class="entry-badges">{badges}</p>')
    if e['meta']: out.append(f'  <p class="entry-meta">{md(e["meta"])}</p>')
    if e['desc']: out.append(f'  <p class="entry-desc">{md(bare(e["desc"]))}</p>')
    if e['when']: out.append(f'  <p class="entry-when">{CLOCK}<span>{md(e["when"])}</span></p>')
    out.append('</li>')
    return '\n'.join(out)

def render_block(sec_id, b):
    bid = f'{sec_id}-{slug(b["title"])}'
    out = [f'<div class="block" id="{bid}">', f'<h3>{md(b["title"])}</h3>']
    k = b['kind']
    if k == 'entries':
        out.append('<ul class="entries">' + '\n'.join(render_entry(e) for e in b['items']) + '</ul>')
    elif k == 'chips':
        lis = []
        for label, url in b['items']:
            inner = f'<a href="{html.escape(url)}">{html.escape(label, quote=False)}</a>' if url else f'<span>{html.escape(label, quote=False)}</span>'
            lis.append(f'<li data-s="{search_text(label, b["title"])}">{inner}</li>')
        out.append('<ul class="chips">' + ''.join(lis) + '</ul>')
    elif k == 'groups':
        rows = [f'<div data-s="{search_text(label, text, b["title"])}"><dt>{md(label)}</dt><dd>{md(bare(text))}</dd></div>' for label, text in b['items']]
        out.append('<dl class="groups">' + ''.join(rows) + '</dl>')
    out.append('</div>')
    return bid, '\n'.join(out)

def render_section(s):
    blocks = [render_block(s['id'], b) for b in s['blocks']]
    inpage = ''.join(f'<a href="#{bid}">{md(b["title"])}</a>' for (bid, _), b in zip(blocks, s['blocks']))
    return f'''<section class="hub-section" id="{s["id"]}" aria-labelledby="{s["id"]}-h">
<h2 id="{s["id"]}-h">{md(s["title"])}</h2>
<nav class="inpage" aria-label="In this section">{inpage}</nav>
{"".join(h for _, h in blocks)}
</section>'''

def new_tab(doc):
    """Links to other sites open in a new tab; links within HelioHub (pages and #anchors) stay in the same tab."""
    return re.sub(r'<a (?![^>]*\btarget=)([^>]*\bhref="[a-z]+:[^"]*"[^>]*)>', r'<a \1 target="_blank" rel="noopener">', doc)

def page():
    index = (ROOT / 'index.html').read_text()
    header = re.search(r'<header class="site-header">.*?</header>', index, re.S).group(0)
    header = header.replace(' aria-current="page"', '').replace('<a href="resources.html">', '<a href="resources.html" aria-current="page">')
    footer = re.search(r'<footer class="site-footer">.*?</script>', index, re.S).group(0)
    toc = []
    for group in ('Opportunities', 'Resources'):
        links = ''.join(f'<li><a href="#{s["id"]}">{html.escape(s["nav"])}</a></li>' for s in SECTIONS if s['group'] == group)
        toc.append(f'<p class="toc-group">{group}</p><ul>{links}</ul>')

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#ffffff">
  <title>Resources | HelioHub</title>
  <meta name="description" content="Heliophysics opportunities and resources in one place: REUs, internships, fellowships, postdocs, conferences, data, software and textbooks.">
  <link rel="icon" type="image/png" href="assets/favicon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Fredoka:wght@500;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <!-- Generated by tools/build_resources.py. Edit the listings there, not here. -->
  {header}

  <main>
    <div class="page-head">
      <img class="corona" src="assets/corona.svg" alt="" aria-hidden="true">
      <div class="wrap">
        <h1>Resources</h1>
        <nav class="jump" aria-label="Start here">
          <a href="#undergraduate">I'm an undergraduate</a>
          <a href="#graduate">I'm a grad student</a>
          <a href="#early-career">I'm a postdoc or early career</a>
        </nav>
      </div>
    </div>

    <div class="wrap hub">
      <aside class="hub-side">
        <div class="search">
          <label for="hub-search" class="visually-hidden">Search resources</label>
          <svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="8.5" cy="8.5" r="5.5"/><path d="m13 13 4.5 4.5"/></svg>
          <input id="hub-search" type="search" placeholder="Search" autocomplete="off" spellcheck="false">
          <kbd aria-hidden="true">/</kbd>
        </div>
        <p class="search-status" id="search-status" role="status" aria-live="polite"></p>
        <nav class="toc" aria-label="Sections">{"".join(toc)}</nav>
      </aside>

      <div class="hub-main">
        <p class="suggest"><strong>Suggest an addition</strong> <a href="{DISCORD}">Share it in the HelioHub Discord</a></p>
        <p class="no-results" id="no-results" hidden>No matches.</p>
        {"".join(render_section(s) for s in SECTIONS)}
      </div>
    </div>
  </main>

  {footer}
  <script src="resources.js" defer></script>
</body>
</html>
'''

if __name__ == '__main__':
    out = ROOT / 'resources.html'
    out.write_text(new_tab(page()))
    n = sum(len(b['items']) for s in SECTIONS for b in s['blocks'])
    print(f'wrote {out.name}: {len(SECTIONS)} sections, {n} listings')
