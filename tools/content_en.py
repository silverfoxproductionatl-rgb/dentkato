# -*- coding: utf-8 -*-
# English content. No English pages exist on dentkato.com; the clinic's own
# English name comes from its logo ("Kato Kazuko Dental Office").
# House rule: no hyphenated compounds or dashes in new English prose.
I = "../assets/img/"

META = dict(
    lang="en", title="Kato Kazuko Dental Office | Dentist in Shimbashi, Tokyo | Bite and Gum Treatment",
    desc="Kato Kazuko Dental Office in Shimbashi, Minato City, Tokyo. We keep drilling and extractions to a minimum and treat bite alignment (BBO) and gum disease with your whole body in mind. Three minutes on foot from JR Shimbashi Station.",
    brand_sub="KATO KAZUKO DENTAL OFFICE", proposal="Renewal proposal preview (hidden from search engines)",
    skip="Skip to content", menu="Menu", tel_label="Call to book",
)

NAV = [("#treatment", "Treatment"), ("#about", "About"), ("#flow", "Your Visit"), ("#price", "Fees"), ("#access", "Hours & Access"), ("#recruit", "Careers")]
DRAWER = NAV + [("#care", "Home care"), ("#reserve", "Book & Contact"), ("#news", "News")]

HERO = dict(
    h1='Keep your own teeth.<br><em>Drill less.</em><br><em>Extract less.</em>',
    sub="We care for your whole body, starting with your mouth. Bite treatment and gum treatment are at the heart of our work, and we take the time to listen before deciding on a treatment plan together with you.",
    cta1="+81 3 3502 5952", cta1s="Call to book", cta2="Free consultation",
    cta_web="Book online", cta_mail="Email us", cta_note="Online bookings are tentative. Please call during office hours to confirm.", drawer_t="Book & contact",
    facts=["3 min walk from JR Shimbashi Sta.", "Right at Uchisaiwaicho Sta. Exit A2", "By appointment (emergencies welcome)", "Japanese health insurance accepted"],
    cap="Waiting room, 2F Otsuka Bldg., Shimbashi", portrait="Dr. Kazuko Kato, Director",
)
CONCEPT = [
    ("Bite treatment", "Using BBO occlusion therapy, we restore a bite that matches the natural balance of your body."),
    ("Gum treatment", "A dedicated hygienist works with each patient. We treat severe gum disease too, and some patients have kept their teeth healthy for over 30 years with monthly maintenance."),
    ("Whole body care", "Nutrition, diet and posture are all part of the picture. Teeth another clinic said must be pulled can be saved in more than 90% of cases with thorough treatment."),
]

SEC = dict(
    treat_eyebrow="Treatment", treat_h="What we treat", treat_lead="Bite and gum care are the foundation of oral health. Rather than treating cavities and gum disease separately, we look at your bite and your whole mouth together.",
    about_eyebrow="About", about_h="About our office",
    equip_eyebrow="Equipment", equip_h="Three digital tools", equip_lead="CT imaging, an intraoral scanner and a digital microscope give us far more precise information, make treatment more accurate, and make it easier to show you exactly what is going on.",
    flow_eyebrow="Your visit", flow_h="How treatment works", flow_lead="Please start by calling us to book. Feel free to tell us briefly about any symptoms when you call.",
    care_eyebrow="Home care", care_h="How to clean your teeth", care_lead="Daily care at home is the most important thing you can do for your teeth. Watch the short videos below.",
    price_eyebrow="Fees", price_h="Treatment fees",
    access_eyebrow="Hours & Access", access_h="Hours and access",
    reserve_eyebrow="Reservation", reserve_h="Booking and contact",
    news_eyebrow="Information", news_h="News",
    recruit_eyebrow="Careers", recruit_h="Join our team",
    links_eyebrow="More", links_h="Blogs and more",
    consult_h="Free consultations", consult_lead="Every mouth is different, and similar symptoms do not always respond to the same treatment. We listen first, explain your condition and the options, and take your history, concerns and wishes into account. We examine your mouth only once you are comfortable with the plan.",
    more="Read more",
)

CONSULT = [
    ("Ask us anything", "Free", "Something feels a little off, you want to know what is happening in your mouth, or you wonder if your bite is involved. Ask us about anything related to your mouth, even if it is not strictly dental."),
    ("Same day exam", "About ¥2,000", "If an exam is done on the day of your consultation, a fee applies. We like to talk face to face, so please book your consultation by phone."),
    ("Second opinions", "Welcome", "If you would like the view of a dentist other than your regular one, we are happy to help."),
]

MESSAGE = dict(
    quote="My job is to give you back<br>the confidence you are missing.",
    body=["A lot has changed in the world and in dentistry since I opened my office in Shimbashi. In the 2000s we mostly treated cavities. Today our care is built around prevention.",
          "How confident are you about your mouth? A hundred percent, seventy, less than fifty? Making up for the confidence you are missing is what I see as my job."],
    name="Dr. Kazuko Kato, Director", role="Tsurumi University School of Dental Medicine / Opened in 1994",
)

TREAT = [
 ("occlusion", "Occlusion", "Bite treatment (BBO)", "Your bite is closely tied to imbalances in your face and body. We check your posture and rebuild a bite that fits you.", "咬",
  f"""<p>Problems with your bite can make teeth hurt and can affect your whole body. Even a single cavity is related to your bite, and cavities that keep coming back usually point to a bite problem. After 40, an untreated bite tends to cause more and more trouble.</p>
<h4>Treatment that improves your body balance</h4>
<p>We start by listening carefully to your story. While we talk, we watch your expressions and how you use your body, which tells us about your chewing habits. That is why each appointment is unhurried. Long standing habits are often involved, so we also ask you to work on your daily routine with us.</p>
<p>When adjusting a bite, we photograph your full standing posture and check how you sit in a special chair. Your bite is then corrected to match a healthy posture.</p>
<div class="pair portrait"><figure><img src="{I}posture-1.jpg" alt="Full body posture photograph" loading="lazy"><figcaption>Standing posture check</figcaption></figure><figure><img src="{I}posture-2.jpg" alt="Posture check" loading="lazy"><figcaption>Posture check</figcaption></figure></div>
<figure style="margin:14px 0"><img src="{I}articulator.jpg" alt="Bite analysis with an articulator" loading="lazy" style="max-width:320px;border-radius:4px"><figcaption class="note">Bite analysis with an articulator</figcaption></figure>
<p>Tests include CT imaging, panoramic head radiographs and lateral head radiographs. We also work with a body therapist to check things from several angles.</p>
<h4>About BBO</h4>
<p>Our bite treatment is based on BBO (Bio Balanced Occlusion) theory. We check the balance of your body and adjust your bite to suit you as an individual. When we recreate the bite you have while holding good posture, your body balance improves as well. A crooked face is almost always caused by the bite.</p>
<p>Insurance based care does not allow enough time for this, so bite treatment is offered as private (self pay) care.</p>
<p class="note">Reference: <a href="http://www.bbo-kamiawase.com/" target="_blank" rel="noopener">BBO study group patient site (Japanese)</a></p>""", "illust/occlusion.svg"),
 ("perio", "Periodontal", "Gum disease treatment", "Our most important area of care. A dedicated hygienist works with you, and severe cases are welcome.", "周",
  f"""<p>Most of the success of gum treatment depends on your own daily habits: <b>1. sleep, 2. balanced nutrition, 3. an early morning routine</b>. Paying attention to these is the first thing we ask of you.</p>
<p>Our role is to remove the buildup on your teeth and jawbone that you can no longer remove yourself. After that, you master your own home care. That is really all there is to it.</p>
<h4>A dedicated hygienist</h4>
<p>A specialist hygienist helps you fully understand your condition. Counseling, brushing instruction and tartar removal each take an hour and a half, and we keep going until you are satisfied. The first three to six months of initial gum treatment and advice are especially important.</p>
<div class="callout">A routine cleaning covered by insurance is fine for what it is, but thirty minutes is nowhere near enough for gum disease care. Please do not confuse a cleaning with gum treatment.</div>
<h4>Step one</h4>
<ol><li>Records: magnified photos of your teeth, severity checks (mobility, bleeding, pus, bone loss), impressions and CT imaging</li><li>We explain your mouth using these records</li><li>If you choose initial gum treatment, we introduce your hygienist and go over the schedule and private fees</li><li>Treatment runs as a course of 10 to 20 visits, one every two to three weeks, with brushing training and thorough tartar and plaque removal</li><li>Maintenance after the course, about once every one to two months</li></ol>
<p><b>PMTC is the foundation of gum treatment.</b> Using dedicated hand instruments and ultrasonic tools, the hygienist cleans both the tooth above the gum line and the root surfaces exposed by bone loss.</p>
<p>Bone lost to gum disease almost never comes back with brushing or cleaning alone. The bacteria and immune factors behind it stay with you for life, so regular maintenance is essential. The overall state of your fillings, crowns and dentures also has a big effect on the result.</p>
<h4>Moderate gum disease case (Mr. D, 55)</h4>
<div class="pair"><figure><img src="{I}perio-before.jpg" alt="Gums at the start of periodontal treatment" loading="lazy"><figcaption>July 2004, start of treatment (with tartar)</figcaption></figure><figure><img src="{I}perio-after.jpg" alt="Gums four months into treatment" loading="lazy"><figcaption>November 2004, four months later</figcaption></figure></div>
<p class="note">Improvement comes from cleanings by the hygienist combined with daily brushing.</p>""", "illust/perio.svg"),
 ("caries", "General", "Cavities, tooth pain and children", "Most fillings are finished in one visit with a natural white result. Pain can also come from your bite.", "歯",
  f"""<h4>Cavity treatment</h4>
<p>By 2021, Japanese elementary school children had only one or two cavities on average. Cavities have dropped sharply, yet many people redo the same treated teeth again and again because of poor care. Most fillings are completed in a single visit with a natural white finish.</p>
<div class="pair portrait"><figure><img src="{I}caries-before.jpg" alt="Tooth before filling" loading="lazy"><figcaption>Before (decay removed)</figcaption></figure><figure><img src="{I}caries-after.jpg" alt="Tooth after filling" loading="lazy"><figcaption>After</figcaption></figure></div>
<h4>Tooth pain</h4>
<p>Sensitivity to cold or heat, or pain when biting, often comes from the bite rather than a cavity. Wisdom teeth, whether erupted or buried, can push the bite out of line and cause vague pain. A shift of just a few tens of microns can make a front tooth ache or move.</p>
<p>Radiographs and scanned impressions make the cause clear. We use an articulator for a full bite analysis (BBO). Grinding can also cause cavity like pain, and a mouthguard can help. A balanced bite on both sides, top and bottom, is essential.</p>
<p>If a tooth chips, we smooth any sharp edge, then restore the shape. If the break is large and painful, extraction may be needed. Chipped teeth also point to a significant bite problem.</p>
<h4>Children's dentistry</h4>
<p>We treat cavities and guide alignment so the adult teeth come in neatly, and we follow your child until all permanent teeth are in. If a front tooth is twisted, early orthodontic care is recommended, and clear aligners are now widely used.</p>""", "illust/caries.svg"),
 ("denture", "Denture", "Dentures (DS Denture)", "Struggling with your dentures? Talk to us. We also offer DS Dentures, precise dentures with no metal clasps.", "床",
  """<p>We often get calls asking how much dentures cost or how to get dentures that do not hurt. One look in your mouth tells us far more. Often we find options, and a tooth you thought had to go can be saved, which may mean you do not need dentures at all. Talking with us is the first step.</p>
<h4>Comprehensive care</h4>
<p>We give urgent relief for pain or trouble chewing, but denture problems usually involve several issues, so we take time to treat the whole mouth. We start with cavities and gum disease, often treat the bite next, and only then make the final denture.</p>
<p>How many of your own teeth remain, whether they can be saved, and how: we explain all of this clearly and start only once you agree.</p>
<h4>DS Denture</h4>
<p>A precise denture with no clasps hooking onto your teeth. It stays in place by suction and puts less strain on your remaining teeth. It is thin, looks natural and feels comfortable, and patients like it.</p>
<h4>About implants</h4>
<p>Dr. Kato trained in oral surgery but focuses entirely on saving natural teeth, so she does not place implants. If you would like implants, we can refer you to a specialist oral surgeon affiliated with Tokyo Medical and Dental University, her senior colleague from her university years.</p>""", "illust/denture.svg"),
 ("aligner", "Aligner", "Clear aligners", "Clear aligners that move your teeth discreetly. Take them out to eat and brush.", "列",
  f"""<p>SureSmile Aligner straightens teeth with clear, removable trays instead of wires. The movement from start to finish is planned from your data, and you switch to a new tray every two to three weeks. Trays need to be worn at least 18 hours a day.</p>
<h4>Process</h4>
<p>Counseling, records, diagnosis, final plan, tray fabrication, fitting. You visit every two to four weeks so we can check progress.</p>
<h4>Benefits</h4>
<ul><li>Clear and hard to notice</li><li>Less discomfort</li><li>Removable for meals and brushing</li><li>Simple trays rarely cause mouth sores</li><li>Suitable for a wide age range</li><li>Scanned impressions have helped keep the cost down</li></ul>
<div class="callout">Aligners do not fully replace traditional braces. Some cases are better suited to wires, and treatment generally focuses on the front teeth.</div>
<h4>Q&amp;A</h4>
<p><b>How long does it take?</b><br>It depends on your teeth. Teeth move at the same speed as with traditional braces, and a device called Vpro can speed things up.</p>
<p><b>How much does it cost?</b><br>It depends on your case, but it is generally less expensive than traditional braces.</p>
<h4>Results with aligners (formerly Star Align)</h4>
<div class="pair"><figure><img src="{I}aligner-before.jpg" alt="Teeth before aligner treatment" loading="lazy"><figcaption>Before: two upper right front teeth out of line</figcaption></figure><figure><img src="{I}aligner-after.jpg" alt="Teeth two years into aligner treatment" loading="lazy"><figcaption>Two years later: the front teeth are moving into place</figcaption></figure></div>""", "illust/aligner.svg"),
 ("whitening", "Whitening", "Whitening", "Choose in office whitening at the clinic or home whitening with a custom tray.", "白",
  f"""<p>There are two types: <b>in office whitening</b> done at the clinic, and <b>home whitening</b>, where you take the gel home and use it yourself.</p>
<div class="pair"><figure><img src="{I}whitening-before.jpg" alt="Teeth before whitening" loading="lazy"><figcaption>Before</figcaption></figure><figure><img src="{I}whitening-after.jpg" alt="Teeth after whitening" loading="lazy"><figcaption>After</figcaption></figure></div>
<p class="note">Photos cannot show color precisely, so please treat them as a rough guide.</p>
<figure style="margin:14px 0"><img src="{I}mouthtray.jpg" alt="Custom tray for home whitening" loading="lazy" style="max-width:260px;border-radius:4px"><figcaption class="note">Whitening tray</figcaption></figure>
<p>If you are worried about sensitivity or anything else, just ask.</p>""", "illust/whitening.svg"),
 ("prevent", "Prevention", "Prevention and cleaning", "Learning to brush well every day and coming in for regular maintenance are both essential.", "防",
  """<p>Preventing cavities and gum disease takes two things: mastering your own daily brushing, and visiting the dentist regularly for maintenance. Everyone is busy these days, so we have made our office an easy place to drop by.</p>
<h4>Counseling and cleaning</h4>
<p>Ask us about anything. Consultations are free.</p>
<p>Have you ever had a cleaning and seen bright red when you rinsed? That is the result of conditions you have built up in your mouth yourself.</p>
<p>We explain what we find in detail and give advice on brushing, diet, daily patterns and simple training that suits you, treating not just your mouth but your whole body.</p>
<div class="video"><iframe data-src="https://www.youtube-nocookie.com/embed/u7HOwxMdU9s?start=4&amp;rel=0" title="Preventive dentistry video" allow="encrypted-media; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>""", "illust/prevent.svg"),
 ("nutrition", "Nutrition", "Nutritional blood testing", "Offered since 2021. Learn your vitamin and mineral balance and how healthy you really are.", "養",
  f"""<p>Orthomolecular nutrition has long been ignored in dentistry. We believe a nutritional approach belongs in every field of medicine, and a growing number of overseas studies report major results with hard to treat and unexplained conditions when doctors and dentists apply it.</p>
<h4>Take a fresh look at what you eat</h4>
<p>The goal is not to find disease, but to find the nutritional gaps that lead to it. This is not a standard health checkup. Irregular hours, mental and physical stress, too little sleep: do any of these sound familiar? Try fixing them one at a time.</p>
<div class="pair"><figure><img src="{I}blood-test.jpg" alt="Nutrition resources in the office" loading="lazy"></figure><figure><img src="{I}supplement.jpg" alt="Supplements" loading="lazy"></figure></div>
<h4>Supplements to fill the gaps</h4>
<p>Almost everyone we have tested has had some shortfall. Replenishing vitamins and minerals is very important for feeling better. We sell professional grade supplements in the office (available only through medical and dental clinics). Adding Kampo herbal medicine makes them even more effective.</p>""", "illust/nutrition.svg"),
 ("seitai", "Body balance", "Body therapy (seitai)", "Once a month a body therapist visits (usually the third Thursday) to help balance your body and bite.", "整",
  f"""<p>Once a month, usually on the third Thursday, a professional body therapist (seitai practitioner) comes to the office. People with bite problems often have an imbalanced body, so we have them checked.</p>
<p>Even a slight tilt of the body changes the position of the head, and with it the bite. When the whole body is in balance, the bite improves and people very often feel better overall.</p>
<figure style="margin:14px 0"><img src="{I}seitai.jpg" alt="Body therapy session in the office" loading="lazy" style="max-width:280px;border-radius:4px"></figure>
<div class="callout">Body therapy: 30 minutes, ¥5,500</div>""", "illust/seitai.svg"),
 ("superlizer", "Super Lizer", "Super Lizer infrared therapy", "Gentle near infrared light improves circulation and relaxes tension around the jaw and mouth.", "温",
  f"""<p>Super Lizer is a light therapy device widely used in medicine. It is not a dangerous laser. It shines a warm infrared light whose wavelength (near infrared, 0.6 to 1.6 μm) reaches below the skin, warming deeper tissue and improving blood flow. Better circulation supports the body's own healing and eases tension, which can relieve pain and strengthen immunity.</p>
<div class="pair portrait"><figure><img src="{I}superlizer-1.jpg" alt="Super Lizer PX unit" loading="lazy"></figure><figure><img src="{I}superlizer-2.jpg" alt="Super Lizer applicators" loading="lazy"></figure></div>
<h4>Use in dentistry</h4>
<p>Shining the light near the stellate ganglion at the base of the neck calms the sympathetic nerves and improves circulation, so oxygen and nutrients travel better. In dentistry we use it during jaw joint and bite treatment to relax the jaw, mouth and surrounding muscles.</p>
<p>It is also used in orthopedics, rehabilitation, pain clinics and professional sports, and is said to help with headaches, frozen shoulder, dizziness, joint pain, whiplash, tinnitus and jaw joint disorders.</p>""", "illust/superlizer.svg"),
]

ABOUT = [
 ("rinen", "Philosophy", "Our philosophy", "Drill as little as possible and keep your own teeth. That is the idea we most want you to know.", "philosophy.jpg", "30%",
  """<p>Dental technology advances every day, yet nothing artificial has ever surpassed a natural tooth. We take that simple truth very seriously, every day.</p>
<p>Caring for your teeth means body and mind working together in good health, and it helps you face life with confidence. Healthy, functional, beautiful teeth make your life shine. And if you start early, it does not have to cost much.</p>
<p>We value communication and trust. We want to be more than a provider of care; we want to walk alongside you.</p>
<h4>Our principles</h4>
<ul><li><b>Patients first:</b> your health and happiness always come first</li><li><b>Skill:</b> true to the fundamentals while embracing modern dentistry</li><li><b>Teamwork:</b> modern care supported by our whole team</li></ul>
<p>Our aim is to keep improving your quality of life.</p>"""),
 ("incho", "Director", "Meet the director", "Trained in oral surgery, Dr. Kato does not place implants. She puts all her effort into saving your natural teeth.", "director-kato.jpg", "20%",
  """<h4>Her approach</h4>
<p>Since the office opened in Shimbashi, the world and dentistry have changed a great deal. In the 2000s the work centered on cavities; today it is built around prevention.</p>
<p>Making up for the confidence patients are missing is how Dr. Kato sees her job. Adults have 28 teeth, and she is committed to saving as many as possible so you can enjoy meals with your own teeth for life. Agreeing on the plan together matters, and reaching a result you are happy with is her goal.</p>
<p>Cavities, gum disease and hidden lifestyle diseases are all results of how we live. Only visiting when it hurts, stopping once the pain is gone, believing gums fully recover after treatment: she invites you to rethink these assumptions, and acts as an advisor on how to build a healthy mouth and body.</p>
<h4>Background</h4>
<ul><li>Graduated from Tsurumi University School of Dental Medicine</li><li>Oral surgery and anesthesiology, Tokyo Medical and Dental University</li><li>Oral surgery and pediatric dentistry, Showa University School of Dentistry; opened her office in 1994</li><li>Member, Japan Academy of Gnathology and Occlusion; Bio Balanced Occlusion study group</li></ul>"""),
 ("whole", "Whole body", "Treating the whole person", "Do you want a quick fix for one tooth, or health that starts from your mouth? We begin by looking at you.", "treatment-room.jpg", "35%",
  """<p>When we meet, we first take a good look at your face. Then we ask whether you want to fix one problem and be done, or look at your whole mouth and build health for your whole body. This matters a lot.</p>
<p>Our office pursues real health, including nutrition, diet and body balance. We work to help your face look better and better. Treatment should be enjoyable for both of us, and the results are often better than expected.</p>
<h4>For example</h4>
<ul><li><b>A badly decayed tooth:</b> we treat the decay and save it with a crown.</li><li><b>Told elsewhere a tooth must be pulled:</b> with thorough care, more than 90% can be saved.</li><li><b>A crooked face:</b> almost always caused by the bite. BBO treatment restores a bite that fits your body.</li><li><b>Loose teeth from gum disease:</b> we begin with initial gum treatment. With monthly maintenance, some patients have kept their teeth for over 30 years.</li></ul>"""),

]

EQUIP = [
 ("ct", "CT", "CT imaging", "Shows the shape of the jaw joints, how narrow the airway is, and how the teeth relate to the skull.", "ct-axeos.jpg",
  "<p>CT scanners are standard in medicine; in dentistry the focus is the head. CT shows the shape of the jaw joints, the airway, and how the teeth line up with the skull, and we use it in bite treatment and to check bone levels in gum treatment.</p><p>Together, CT, the scanner and the microscope give us far more precise information, more accurate treatment and clearer explanations.</p>"),
 ("scanner", "Scanner", "Intraoral scanner", "Scans the shape of your teeth instead of taking messy impressions.", "scanner-primescan.jpg",
  "<p>Instead of impression paste, the scanner captures the shape of your teeth digitally. We use it for bite analysis and to create data for clear aligners. Sending scans instead of physical impressions has also helped lower the cost of aligner treatment.</p>"),
 ("micro", "Microscope", "NextVision digital microscope", "A digital magnifier that works like a microscope.", "nextvision.jpg",
  "<p>NextVision is a digital microscope that magnifies like a traditional microscope. We can view the magnified image together on a monitor, so you see with your own eyes what is happening in your mouth.</p>"),
]

FLOW = [
 ("first", "Step 01", "First visit and consultation", "We ask about your concerns, history and habits, then discuss next steps with you.", "初",
  """<p>Please call to book, and feel free to mention any symptoms briefly.</p>
<h4>First visit (consultation)</h4><p>We ask in detail about your concerns, your dental history and your daily habits, check your teeth, and discuss what comes next.</p>
<h4>Second visit (sometimes done on the first day)</h4><p>Tests as needed: radiographs, full body and intraoral photos, impressions and gum pocket checks. We also check saliva flow and your autonomic nervous system.</p>
<h4>Treatment</h4><p>Most patients have several issues at once, such as cavities, gum disease, alignment and bite. Many also have back pain, migraines, stiff shoulders or nerve pain. We take these into account, explain which treatment comes first and what can be done in parallel, and begin once you understand and agree.</p>"""),
 ("flow-perio", "Flow", "Gum treatment step by step", "Your own hygienist, starting with brushing training and moving through a stable phase into maintenance.", "周",
  """<p>Gum disease needs care for as long as you have teeth, so ongoing treatment and management are key. Each patient has a dedicated hygienist, and the dentist always checks in.</p>
<h4>Step 1: Initial therapy</h4><p>Your hygienist explains the state of each tooth and asks about your habits and general health. From the second visit we work on brushing. This brushing training is the most important part; once it becomes a habit, your health improves quickly. Most people need one to two months to get there.</p>
<h4>Step 2: Thorough tartar removal</h4><p>The hygienist removes tartar above the gums and deep below them. Patients who brush well get to enjoy watching things improve.</p>
<h4>Step 3: Stable phase</h4><p>Tartar is gone and the gums have tightened, marking the end of three to six months of initial therapy. The gums keep improving even from here.</p>
<h4>Step 4: Maintenance</h4><p>Visits every one to two months keep things stable. Statistically, waiting more than three months usually leads to decline.</p>
<h4>Step 5: Final restorations</h4><p>Teeth given temporary care receive final crowns (metal or ceramic), and new dentures are made if needed.</p>"""),
 ("flow-occ", "Flow", "Bite treatment step by step", "An hour or more of listening, then tests, a treatment plan and splint adjustments.", "咬",
  """<h4>Step 1: An hour to an hour and a half of conversation</h4><p>We ask about symptoms in your mouth and body, past treatment and conditions such as high blood pressure, diabetes, heart disease or stroke. Then we take impressions, radiographs and photos, and check your posture and bite. We may also check your autonomic balance and run a nutritional blood test.</p>
<h4>Step 2: Head imaging</h4><p>CT shows the jaw joints, the airway and how your teeth relate to your skull.</p>
<h4>Step 3: Treatment plan</h4><p>We plan treatment from your radiographs, impressions and bite diagnosis.</p>
<h4>Step 4: Body therapy (if needed)</h4><p>For symptoms caused by body imbalance, such as stiff shoulders, back pain or migraines, body therapy helps restore good posture. We also use Super Lizer.</p>
<h4>Step 5: Splint</h4><p>After fitting, you walk for 15 to 30 minutes and we adjust the splint until both sides touch evenly. One or two adjustments over one week to one month are needed. A splint is not a fix on its own; the right exercise helps you notice imbalances.</p>
<h4>After: Maintenance</h4><p>Splints are checked every three to six months. We usually start with a night splint and sometimes add a daytime one. Symptoms build up over years, so improvement also comes gradually.</p>"""),
 ("flow-denture", "Flow", "Denture treatment step by step", "Relief on day one, a treatment plan on the second visit, and a new denture once your bite is stable.", "床",
  """<h4>Step 1: First visit</h4><p>We learn what bothers you about your current denture and your general health, then check cavities, gums, remaining teeth, bite and the denture itself (about 90 minutes including radiographs). We try to relieve pain or chewing trouble the same day. A consultation only visit is fine; just let us know when booking.</p>
<h4>Step 2: Treatment plan</h4><p>Based on what we learned, we explain the plan, including budget.</p>
<h4>Step 3: Cavities and gums first</h4><p>The timing of bite treatment depends on the case, and we discuss it with you at each stage.</p>
<h4>Step 4: Your new denture</h4><p>Once your bite is stable, we start on the new denture. This can take months or even years and needs your effort too: exercise, daily routine and diet. Together we choose between metal base, acrylic base and DS Denture.</p>"""),
 ("maintenance", "Maintenance", "Regular checkups", "Once you are healthy again, this is the starting line. We check regularly that old habits have not crept back.", "守",
  """<p>Your health is back. This is where it really starts, and maintenance from here on is what keeps it that way.</p>
<p>We check whether your home care has slipped and look for problems you may not notice. Everyone misses spots, even when they think they brush well. Untreated gum disease keeps destroying the bone that holds your teeth. Lost bone does not come back, but its progress can be slowed dramatically.</p>
<p>Chewing well every day wears teeth down, so every three to six months we check your chewing habits and adjust the height and balance of your bite.</p>
<div class="callout">Mastering your own daily care is the single best way to protect your teeth. Think of the hygienist's work as cleaning the areas below the gums that you cannot reach yourself.</div>"""),
]

VIDEOS = [
 ("sGcjEDcKo-s", "Floss", "How to floss", "Slide the floss gently between teeth and rub each side until it no longer feels slimy.",
  "<ol><li>Slide the floss gently into the contact between two teeth.</li><li>Rub up the side of each tooth until it no longer feels slimy.</li><li>Do the same for the back teeth. Following the tooth surface, it should not hurt.</li><li>Clean the very last tooth as well.</li><li>Repeat for the upper teeth until the slimy feeling is gone.</li></ol>"),
 ("B01jlERg27Y", "Interdental", "Using an interdental brush", "It is not a toothpick. Choose a size that fits the gap.",
  "<ol><li>Many people use these brushes and still leave plaque behind.</li><li>Removing food is not enough.</li><li>Choose a size that fits the gap. Our hygienists can advise you.</li><li>Move it back and forth along each tooth surface.</li><li>If it feels slimy, rinse and keep going until that feeling is gone.</li></ol>"),
 ("rZeBY6Ke2cI", "Brushing", "Brushing tips", "Pay attention to the gum line and the sides of teeth between neighbors.",
  "<ol><li>Beyond the basics, here are a few finer points.</li><li>Focus on the line where tooth meets gum and the sides of the teeth facing each other.</li><li>A small brush helps in hard to reach places.</li><li>There are many other tools for thorough cleaning. Ask us.</li></ol>"),
]

PRICE = dict(
    ins_title="Covered by insurance", ins_tag="INSURANCE", self_title="Private care", self_tag="PRIVATE",
    ins=[("Metal crown", "", "¥4,500 to ¥7,000"), ("White crown", "", "¥4,600 to ¥5,800"), ("Metal inlay", "", "¥2,800 to ¥3,500"),
         ("White composite filling", "", "from ¥1,200"), ("Cleaning", "", "¥2,000 to ¥4,000"), ("Partial or full denture (one jaw)", "", "¥5,000 to ¥15,000")],
    self=[("Initial gum treatment", "", "¥250,000 to ¥300,000"), ("BBO bite treatment", "", "¥200,000 to ¥300,000"), ("Gold crown", "per tooth", "from ¥140,000"),
          ("Ceramic crown", "per tooth", "from ¥170,000"), ("Zirconia crown", "per tooth", "from ¥180,000"), ("Aesthetic crown", "especially front teeth, per tooth", "from ¥165,000"),
          ("Denture (one jaw), acrylic", "", "from ¥200,000"), ("Denture (one jaw), metal base", "", "from ¥400,000"), ("Body therapy", "30 minutes", "¥5,500")],
    tax="Consumption tax is added to all private care fees (except body therapy).",
    note1_t="Private care and insurance",
    note1=["Private care lets us treat you the way that suits you best. We use better materials and take time for fine adjustments, with skilled hygienists and technicians working alongside the dentist.",
           "Insurance care follows set methods and materials, so the whole approach differs, not just the materials and price. Problems that built up over decades cannot be fixed for good in one or two months. We talk it through until you are comfortable before starting."],
    note2_t="Medical expense deduction",
    note2=["Private dental fees qualify for Japan's medical expense deduction. Expenses above ¥100,000 a year (or 5% of income if total income is under ¥2 million) can be deducted, and filing a tax return may get you a refund.",
           "Purely cosmetic work does not qualify, but treatment using standard materials such as gold or ceramic does. With a dental loan, the amount paid by the finance company counts (interest and fees do not). Please check with your tax office for details."],
    nta='<a href="https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1120.htm" target="_blank" rel="noopener">National Tax Agency (Japanese)</a>',
)

ACCESS = dict(
    photos=[("access-station.jpg", "Next to Uchisaiwaicho Sta. Exit A2"), ("access-building.jpg", "2F, Otsuka Building"), ("access-entrance.jpg", "Our entrance on 2F")],
    name="Kato Kazuko Dental Office", zip="105-0004", addr="2F Otsuka Bldg., 1-18-19 Shimbashi, Minato City, Tokyo",
    rows=[("Address", "2F Otsuka Bldg.<br>1-18-19 Shimbashi, Minato City<br>Tokyo 105-0004"), ("Phone / Fax", '<a href="tel:+81335025952">+81 3 3502 5952</a>'), ("Access", "3 min walk from JR Shimbashi Station<br>Right at Exit A2, Uchisaiwaicho Station (Toei Mita Line)"),
          ("Visits", "By appointment (emergencies welcome)<br>Japanese health insurance accepted"), ("Closed", "Saturdays, Sundays and national holidays")],
    days=["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
    slots=[("10:00 to 18:00", ["on", "on", "on", "on", "on", "off", "off"]), ("18:00 to 19:00", ["on", "off", "on", "off", "off", "off", "off"])],
    hours_note="Open until 7:00 PM on Monday and Wednesday, and until 6:00 PM on Tuesday, Thursday and Friday. Please book by phone, and let us know early if you need to cancel.",
    gmap="Open in Google Maps",
)

RESERVE = dict(
    tel_s="All visits are by appointment. Please call first.", web_s="Check availability and book tentatively, then call to confirm.", mail_s="Replies can be slow. If it is urgent, please call.",
    tel_t="Book by phone", tel_p="All visits are by appointment. Please call first. We like to talk face to face, so consultations are booked by phone too. Staff mainly speak Japanese.",
    web_t="Online tentative booking", web_p="You can check availability online. After a tentative online booking, please always call us during office hours to confirm; unconfirmed bookings may not be seen. Appointments are unhurried, so please allow one to two hours.",
    web_btn="Check availability on AirRESERVE (external, Japanese)",
    mail_t="Email", mail_p="Email replies are often delayed. If it is urgent, please call.",
    mail_btn="Write an email",
    form_note="The existing site's mail form (postmail) is not connected in this preview, so this links directly to the office email.",
)

NEWS = [("2024-10-11", "We are gradually updating our website."), ("2021-04-08", "In March we introduced an intraoral scanner, the NextVision digital microscope and CT head imaging."),
        ("2021-03-17", "We are hiring dental hygienists and dental assistants."), ("2016-04-18", "We started clear aligner treatment with Star Align."),
        ("2016-02-01", "Actress Kazuko Kato, who shares the director's name, stopped by our office on the NTV program Burari Tochu Gesha no Tabi aired on January 30. We had a lot of fun talking about our shared name."),
        ("2015-09-09", "We introduced Super Lizer infrared therapy."), ("2014-07-09", "We started a staff blog, including relaxed topics that have nothing to do with teeth.")]

RECRUIT = ("recruit-card", "Careers", "Hiring dental hygienists and assistants", "We are looking for people with passion and pride who can judge for themselves what needs to be done.", "募",
  """<p>We would love to work with people who bring passion and pride, and who go beyond assigned tasks to decide for themselves what needs doing. Age does not matter, and experience is valued. For assistants, good customer service manners help patients feel at ease.</p>
<h4>Dental hygienist (full time or part time)</h4><ul><li>Requirements: able to handle hygiene instruction and gum care, about three years of experience, motivated</li><li>Pay: full time ¥290,000 to ¥350,000 a month (experienced) / part time ¥1,900 to ¥3,000 an hour</li></ul>
<h4>Dental assistant (full time or part time)</h4><ul><li>Requirements: about two years of experience</li><li>Pay: full time ¥260,000 to ¥280,000 a month / part time ¥1,600 to ¥1,800 an hour</li></ul>
<h4>For both</h4><ul><li>Hours: Mon and Wed 9:30 to 19:30, Tue, Thu and Fri 9:30 to 18:30 (some overtime; part time hours negotiable)</li><li>Days off: Saturdays, Sundays, holidays, year end, summer, paid leave</li><li>Access: 3 min from JR Shimbashi Station, right at Uchisaiwaicho Station</li><li>How to apply: call or email us and we will arrange an interview</li></ul>
<p class="note">Terms are as listed on the current site. Please contact us for the latest openings.</p>
<div class="sheet-foot"><a class="btn primary" href="tel:+81335025952">Call +81 3 3502 5952</a><a class="btn" href="mailto:k-kato@k5.dion.ne.jp?subject=Job%20application">Apply by email</a></div>""")

LINKS = [("https://dentkato.com/blog/", "Director's blog", "Japanese"), ("https://ameblo.jp/dentkato", "Staff blog", "Japanese"),
         ("https://dentkato.com/info.html", "Dental Information", "Our in office newsletter, No.41 to 144 (Japanese)"), ("https://g.page/r/CZQ3UXGKC4PWEAE/review", "Write a review", "Share your experience on Google")]

FOOT = dict(about="Drill as little as possible, keep your own teeth, and build health for your whole body starting with your mouth.", menu_t="Site menu", contact_t="Book and contact",
            copy="Copyright © 2012 KatoKazuko Dental Office All Rights Reserved.")
