# Simplified homepage (EN / ZH / MS): core line verbatim (H[k]["pos"] from home_pages), no definition line,
# Hero, the five services, a brief six-piece overview linking to /services/, one CTA.
import urllib.parse, html, re
from home_pages import H, HFAQ, _home_faq, _faq_plain
from services_page import P as SP
from solutions import PAGES
from articles_pages import ARTICLES, DATE_FMT

WA = "https://wa.me/60196273143"
D = "https://www.hunterfoomedia.com"

META = {
 "en": ("AI Agency in Malaysia | AI Automation | Hunter Foo Media",
        "Kuala Lumpur AI agency helping SMEs in Malaysia and Singapore manage WhatsApp enquiries, automate routine work and build custom AI systems."),
 "zh": ("马来西亚企业 AI 自动化｜AI Agency｜Hunter Foo Media",
        "Hunter Foo Media 位于吉隆坡，为马来西亚和新加坡中小企业提供 AI 顾问、WhatsApp 客户跟进、流程自动化与定制 AI 系统。"),
 "ms": ("Automasi AI & Agensi AI di Malaysia | Hunter Foo Media",
        "Agensi AI di Kuala Lumpur yang membantu PKS Malaysia dan Singapura mengurus pertanyaan WhatsApp, mengautomasikan tugas rutin dan membina sistem AI."),
}
for _k, (_t, _d) in META.items():
    H[_k]["title"], H[_k]["desc"] = _t, _d

H["en"].update(
    h1='AI agency in Malaysia <span class="orange">for SMEs</span>',
    pos="We help your team reply to WhatsApp enquiries, automate routine work and build custom AI systems.",
    fde_in="Based in Kuala Lumpur, we work alongside your team as a Forward Deployed Engineer (FDE).")
H["zh"].update(
    h1='马来西亚中小企业的<span class="orange">AI 顾问团队</span>',
    pos="我们帮你跟进 WhatsApp 咨询、自动处理重复工作，按业务需要定制 AI 系统。",
    fde_in="团队位于吉隆坡，以驻场 AI 工程师（FDE）的方式和你的员工一起做。")
H["ms"].update(
    h1='Agensi AI di Malaysia <span class="orange">untuk PKS</span>',
    pos="Kami membantu pasukan anda membalas pertanyaan WhatsApp, mengautomasikan kerja rutin dan membina sistem AI.",
    fde_in="Berpangkalan di Kuala Lumpur, kami bekerja bersama pasukan anda sebagai Forward Deployed Engineer (FDE).")

X = {}
X["en"] = dict(
 see="See our services", demo="Try AI Demo", sve="WHAT WE DO", svh="Five services",
 lines=["A monthly meeting to advise where AI fits, what to do first and how.",
        "A company website that Google and AI assistants can read and find.",
        "Your web pages and Google Business Profile, kept up to date.",
        "8 posts and 2 AI reels a month. You approve before anything is published.",
        "Built around your company: an AI that answers from your documents, workflows, calendar and more."],
 tags=["Contact us on WhatsApp for a quote", "Contact us on WhatsApp for a quote", "Contact us on WhatsApp for a quote", "Contact us on WhatsApp for a quote", "Contact us on WhatsApp for a quote"],
 aie="SIX DIGITAL EMPLOYEES", aih="Three serve your customers. Three help your team.", out="Outside", inn="Inside", aigo="See what each one does →",
 nte="FROM OUR NOTES", nth="Notes for businesses keeping up with AI",
 ntp="Notes from real work: checks a Malaysian owner can run today, whether to hire an AI engineer, Malaysia's Budget 2027 SME AI grant, and how a business can keep pace with AI.",
 nall="All notes →",
 nblurb={"decisions-a-malaysian-boss-already-makes": "This week's AI updates as checks a Malaysian owner can run today: who approves a quote, whether a call promise was followed up, and whether you can see what changed in a file.",
         "what-is-a-forward-deployed-engineer": "Owners ask if they should hire an AI engineer or buy software first. My view: bring a Forward Deployed Engineer (FDE) inside the company first, then decide.",
         "budget-2027-malaysia-sme-ai-grant": "Budget 2027 announced an SME AI grant, but the money is not in hand yet. What to do first, and what I look at when I go into a company.",
         "ai-tools-keep-changing-your-bottleneck-does-not": "This week's AI updates, and why the work is still to make your website and Google Business Profile clear enough to be chosen.",
         "keeping-your-business-in-step-with-ai": "How a business can keep pace with AI: start with trust and a website, then a funnel from social media to WhatsApp.",
         "meta-hiring-ads-singapore-sme": "What to get right before running Meta hiring ads in Singapore: the rules, fair wording, and WhatsApp follow-up."},
 cnote="Malaysian number +60196273143. English, Chinese or BM.",
 stage_k="FOUR STAGES", stage_h="Which stage is your company at?",
 stage_p1="The same Malaysian company handles 100 customer enquiries a day at four stages, from no AI (12 hours) to a digital employee plus an AI system with an FDE (1 hour).",
 stage_label="Video, 1 minute 36 seconds, English voiceover. The same Malaysian company handles 100 customer enquiries a day at four stages, from no AI to a digital employee plus an AI system with a Forward Deployed Engineer.",
 stage_jump="See the four stages →", vid="en")
X["zh"] = dict(
 see="看我们的服务", demo="试用 AI 演示", sve="我们做什么", svh="五项服务",
 lines=["每月一次顾问会议，告诉你哪里适合用 AI、先做什么、怎么做。",
        "Google 和 AI 助手读得懂、找得到的公司网站。",
        "网页和 Google Business Profile，持续更新。",
        "每月 8 篇帖子加 2 条 AI 短视频，你批准后才发布。",
        "按你的公司量身做：用公司资料回答问题的 AI、自动流程、日历等。"],
 tags=["欢迎 WhatsApp 咨询报价", "欢迎 WhatsApp 咨询报价", "欢迎 WhatsApp 咨询报价", "欢迎 WhatsApp 咨询报价", "欢迎 WhatsApp 咨询报价"],
 aie="六位数字员工", aih="三位服务客户，三位帮团队。", out="对外", inn="对内", aigo="看每一位做什么 →",
 nte="来自我们的笔记", nth="帮企业跟上 AI 的笔记",
 ntp="从实际工作写出的笔记：马来西亚老板今天就能核对的几件事、要不要请一个 AI 工程师、2027 财政预算案里的中小企业 AI 补助，以及企业怎样跟上 AI。",
 nall="全部笔记 →",
 nblurb={"decisions-a-malaysian-boss-already-makes": "把这周的 AI 更新，收成马来西亚老板今天就能核对的几件事：报价发出去之前谁点头、电话里答应过的事有没有人跟、文件改了能不能看见。",
         "what-is-a-forward-deployed-engineer": "不少老板问，要跟上 AI，该请一个 AI 工程师，还是先买软件。我的看法是：先让驻场 AI 工程师（FDE）进场，再决定。",
         "budget-2027-malaysia-sme-ai-grant": "2027 财政预算案里有中小企业 AI 补助，但钱还没下来。先别急着申请，以及我进到企业里会先看什么。",
         "ai-tools-keep-changing-your-bottleneck-does-not": "本周 AI 更新，以及为什么该先做的事没变：把网站和 Google Business Profile 写清楚。",
         "keeping-your-business-in-step-with-ai": "企业怎样跟上 AI：先建立信任、从网站开始，再做从社交媒体到 WhatsApp 的销售漏斗。",
         "meta-hiring-ads-singapore-sme": "在新加坡投 Meta 招聘广告前要先做对的事：规则、公平的写法，以及用 WhatsApp 跟进。"},
 cnote="马来西亚号码 +60196273143。中文、英文或马来文都可以。",
 stage_k="四个阶段", stage_h="你的公司在哪个阶段？",
 stage_p1="同一家马来西亚公司，一天 100 个客户询问，四个阶段：从没有 AI（12 小时），到数字员工加 AI 系统、再加驻场工程师（1 小时）。",
 stage_label="短片，1 分 36 秒，普通话旁白，简体中文字幕。同一家公司一天 100 个客户询问，四个阶段，从没有 AI 到数字员工加 AI 系统，并有驻场 AI 工程师。",
 stage_jump="看四个阶段 →", vid="zh")
X["ms"] = dict(
 see="Lihat perkhidmatan kami", demo="Cuba Demo AI", sve="APA KAMI BUAT", svh="Lima perkhidmatan",
 lines=["Mesyuarat perunding sebulan sekali: di mana AI sesuai, apa dibuat dahulu dan bagaimana.",
        "Laman web syarikat yang boleh dibaca dan ditemui oleh Google dan pembantu AI.",
        "Halaman web dan Google Business Profile anda, sentiasa dikemas kini.",
        "8 hantaran dan 2 reel AI sebulan. Anda luluskan sebelum diterbitkan.",
        "Dibina khas untuk syarikat anda: AI yang menjawab daripada dokumen anda, aliran kerja, kalendar dan lagi."],
 tags=["Hubungi kami di WhatsApp untuk sebut harga", "Hubungi kami di WhatsApp untuk sebut harga", "Hubungi kami di WhatsApp untuk sebut harga", "Hubungi kami di WhatsApp untuk sebut harga", "Hubungi kami di WhatsApp untuk sebut harga"],
 aie="ENAM PEKERJA DIGITAL", aih="Tiga melayan pelanggan anda. Tiga membantu pasukan anda.", out="Di luar", inn="Di dalam", aigo="Lihat apa setiap satu buat →",
 nte="DARIPADA CATATAN KAMI", nth="Catatan untuk perniagaan yang mahu kekal seiring dengan AI",
 ntp="Catatan daripada kerja sebenar: semakan yang boss di Malaysia boleh buat hari ini, patut ke upah jurutera AI, geran AI PMKS dalam Belanjawan 2027, dan cara perniagaan kekal seiring dengan AI.",
 nall="Semua catatan →",
 nblurb={"decisions-a-malaysian-boss-already-makes": "Kemas kini AI minggu ini dijadikan semakan yang boss di Malaysia boleh buat hari ini: siapa lulus sebut harga, janji dalam panggilan ada siapa susul, dan perubahan dalam fail nampak atau tidak.",
         "what-is-a-forward-deployed-engineer": "Ramai boss tanya, patut ke upah jurutera AI atau beli perisian dahulu. Pandangan saya: bawa Forward Deployed Engineer (FDE) masuk dahulu, kemudian baru putuskan.",
         "budget-2027-malaysia-sme-ai-grant": "Belanjawan 2027 ada geran AI PMKS, tetapi duit belum sampai. Apa yang patut dibuat dahulu, dan apa yang saya tengok bila masuk syarikat.",
         "ai-tools-keep-changing-your-bottleneck-does-not": "Kemas kini AI minggu ini, dan kenapa kerja yang perlu dibuat masih sama: pastikan laman web dan Google Business Profile cukup jelas untuk dipilih.",
         "keeping-your-business-in-step-with-ai": "Cara perniagaan kekal seiring dengan AI: mula dengan kepercayaan dan laman web, kemudian corong dari media sosial ke WhatsApp.",
         "meta-hiring-ads-singapore-sme": "Apa yang perlu dibetulkan sebelum iklan pengambilan pekerja Meta di Singapura: peraturan, ayat yang adil, dan susulan WhatsApp."},
 cnote="Nombor Malaysia +60196273143. Bahasa Inggeris, Cina atau BM.",
 stage_k="EMPAT PERINGKAT", stage_h="Di peringkat mana syarikat anda?",
 stage_p1="Syarikat Malaysia yang sama mengendalikan 100 pertanyaan pelanggan sehari pada empat peringkat, daripada tanpa AI (12 jam) hingga pekerja digital bersama sistem AI dengan FDE (1 jam).",
 stage_label="Video, 1 minit 36 saat, suara bahasa Inggeris. Syarikat Malaysia yang sama mengendalikan 100 pertanyaan pelanggan sehari pada empat peringkat, daripada tanpa AI hingga pekerja digital bersama sistem AI dengan Forward Deployed Engineer.",
 stage_jump="Lihat empat peringkat →", vid="en")

def _stage(k):
    x = X[k]
    lang = x["vid"]
    label = html.escape(x["stage_label"], quote=True)
    # preload=none: the mp4 is not fetched until the visitor presses play. No autoplay (voiceover).
    return ('<section class="paper hm-sec" id="stages" aria-labelledby="hm-stages-h"><div class="wrap section hm-stages">'
            '<figure class="hm-stages-media"><video class="hm-stages-video" controls playsinline preload="none" '
            'poster="/assets/video/hfm-ai-stages-%s.webp" width="1080" height="1920" aria-label="%s" title="%s" '
            'src="/assets/video/hfm-ai-stages-%s.mp4"></video></figure>'
            '<div class="hm-stages-copy"><p class="pd-kicker">%s</p><h2 class="hm-h2" id="hm-stages-h">%s</h2>'
            '<p class="hm-p">%s</p></div></div></section>\n'
            % (lang, label, label, lang, x["stage_k"], x["stage_h"], x["stage_p1"]))

def _main(k):
    h = H[k]; x = X[k]; s = SP[k]
    wa = WA + "?text=" + urllib.parse.quote(h["wamsg"], safe="")
    o = []
    o.append('<section class="wrap hm-hero"><p class="eyebrow"><i></i>%s</p><h1>%s</h1>'
             '<p class="hm-parts"><span class="hm-part"><b>%s</b> %s</span><span class="hm-part"><b>%s</b> %s</span></p>'
             '<p class="hm-pos">%s</p><p class="hm-fde">%s</p>'
             '<div class="hm-ctas"><a class="button" href="%s" target="_blank" rel="noopener noreferrer">%s <span aria-hidden="true">↗</span></a>'
             '<a class="button ghost" href="/services/">%s <span aria-hidden="true">→</span></a></div></section>\n'
             % (h["eyebrow"], h["h1"], h["part_out_k"], h["part_out"], h["part_in_k"], h["part_in"],
                h["pos"], h["fde_in"], wa, h["cta_wa"], x["see"]))
    o.append(_stage(k))
    short = lambda n: re.split(r"\s*[｜|]\s*", n, maxsplit=1)[0]
    qlink = '<a href="%s" target="_blank" rel="noopener noreferrer">%s <span aria-hidden="true">↗</span></a>' % (wa, x["tags"][0])
    def one_card(i, sid, name):
        jump = '<p class="hm-stage-jump"><a class="hm-link" href="#stages">%s</a></p>' % x["stage_jump"] if sid == "custom-ai" else ""
        target = {"ai-consultant": PAGES["consult"]["path"], "website-building": "/website-design/",
                  "custom-ai": PAGES["custom"]["path"]}.get(sid, "/services/#" + sid)
        return '<li><a href="%s"><span class="hm-n">%d</span><h3>%s</h3><p>%s</p></a><p class="hm-price">%s</p>%s</li>' % (target, i + 1, short(name), x["lines"][i], qlink, jump)
    cards = "".join(one_card(i, sid, name) for i, (sid, name, d_, p_, l_) in enumerate(s["services"]))
    o.append('<section class="paper hm-sec" id="services"><div class="wrap section"><p class="pd-kicker">%s</p><h2 class="hm-h2">%s</h2>'
             '<ol class="hm-cards hm-cards-light hm-cards-5 hm-svc">%s</ol>'
             '<p class="hm-demo"><a class="button" href="/demo/">%s <span aria-hidden="true">→</span></a></p></div></section>\n' % (x["sve"], x["svh"], cards, x["demo"]))
    o[-1] = o[-1][:-len('</div></section>\n')] + '<p class="hm-links">' + "".join(
        '<a class="hm-link" href="%s">%s →</a>' % (PAGES[key]["path"], html.escape(PAGES[key]["text"][k][0]))
        for key in ("kl", "sg", "automation", "custom")) + '</p></div></section>\n'
    chips = lambda a, b: "".join('<span class="hm-chip">%s</span>' % s["six"][i][0] for i in range(a, b))
    o.append('<section class="wrap section hm-sec hm-dark" id="six"><p class="eyebrow"><i></i>%s</p><h2 class="hm-h2">%s</h2>'
             '<p class="hm-six-l">%s</p><div class="hm-chips">%s</div><p class="hm-six-l">%s</p><div class="hm-chips">%s</div>'
             '<p class="hm-links"><a class="hm-link" href="/services/#ai-can-do">%s</a></p></section>\n'
             % (x["aie"], x["aih"], x["out"], chips(0, 3), x["inn"], chips(3, 6), x["aigo"]))
    cards = "".join('<li><a href="/notes/%s/"><time datetime="%s">%s</time><h3>%s</h3><p>%s</p></a></li>'
                    % (a["slug"], a["date"], DATE_FMT[k](a["date"]), a[k]["h1"], x["nblurb"][a["slug"]]) for a in ARTICLES if a["slug"] in x["nblurb"])
    o.append('<section class="paper hm-sec" id="notes"><div class="wrap section"><p class="pd-kicker">%s</p><h2 class="hm-h2">%s</h2><p class="hm-lede">%s</p>'
             '<ul class="hm-notes">%s</ul><p class="hm-links"><a class="hm-link" href="/notes/">%s</a></p></div></section>\n'
             % (x["nte"], x["nth"], x["ntp"], cards, x["nall"]))
    o.append(_home_faq(k))
    o.append('<section class="wrap section contact" id="contact"><p class="eyebrow"><i></i>%s</p><div class="contact-row"><h2>%s</h2><div class="contact-actions">'
             '<a class="button whatsapp" data-wa="%s" href="%s" target="_blank" rel="noopener noreferrer">WhatsApp +60196273143 <span aria-hidden="true">↗</span></a>'
             '<!--email_off--><a class="email-link" href="mailto:hunter@hunterfoomedia.com">hunter@hunterfoomedia.com <span aria-hidden="true">↗</span></a><!--/email_off--><p>%s</p></div></div></section>\n'
             % (h["ce"], h["ch"], html.escape(h["wamsg"]), wa, x["cnote"]))
    return "\n" + "".join(o)


def _ld(k):
    h = H[k]; x = X[k]; u = D + "/"
    vid = x["vid"]
    return {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "@id": D + "/#website", "url": u, "name": "Hunter Foo Media", "publisher": {"@id": D + "/#organization"}},
        {"@type": "WebPage", "@id": u + "#webpage", "url": u, "name": h["title"], "description": h["desc"], "about": {"@id": D + "/#organization"}, "isPartOf": {"@id": D + "/#website"}},
        {"@type": "Person", "@id": D + "/#founder", "name": "Hunter Foo", "jobTitle": "Founder", "image": D + "/assets/hunter-foo-portrait.jpeg",
         "sameAs": ["https://www.linkedin.com/in/hunterfoo3143/"], "worksFor": {"@id": D + "/#organization"}},
        {"@type": "VideoObject", "@id": u + "#stages-video", "name": x["stage_h"],
         "description": x["stage_p1"],
         "thumbnailUrl": D + "/assets/video/hfm-ai-stages-%s.jpg" % vid,
         "contentUrl": D + "/assets/video/hfm-ai-stages-%s.mp4" % vid,
         "uploadDate": "2026-12-07", "duration": "PT1M36S",
         "inLanguage": "zh-Hans" if vid == "zh" else "en",
         "publisher": {"@id": D + "/#organization"}},
        {"@type": "FAQPage", "@id": u + "#faq", "url": u + "#faq", "isPartOf": {"@id": u + "#webpage"},
         "mainEntity": [{"@type": "Question", "name": _faq_plain(q), "acceptedAnswer": {"@type": "Answer", "text": _faq_plain(a)}} for q, a in HFAQ[k]["qa"]]}]}

HOME2 = {k: {"title": H[k]["title"], "desc": H[k]["desc"], "main": _main(k), "ld": _ld(k)} for k in H}
