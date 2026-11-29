# Standalone "Website design" page (/website-design/, EN / ZH / MS). Copy written natively per language.
# Rules: no numeric prices (quotes via WhatsApp); no "from/起/Dari"; no timelines; no ranking or
# AI-recommendation promises; no client website portfolio or testimonials (none exist); custom scope by written quote.
import urllib.parse, html
from products_pages import WB, CHECK, ICON, fee_btn, founding_note

WA = "https://wa.me/60196273143"
D = "https://www.hunterfoomedia.com"
ZH = '<span lang="zh-Hans">中文</span>'
ZH_EN = "Chinese"
ZH_MS = "Cina"

P = {}
P["en"] = dict(
 title="Website Design Malaysia | SEO + AEO/GEO | Hunter Foo Media",
 desc="FDE (Forward Deployed Engineer) website design for Malaysia and Singapore businesses: a company site, or one with SEO + AEO/GEO. WhatsApp +60196273143.",
 eyebrow="WEBSITE DESIGN · MALAYSIA",
 h1='Website design in Malaysia: <span class="orange">a company website customers and AI can find</span>',
 lede=["We're a Kuala Lumpur team building company websites for businesses in Malaysia and Singapore. Two packages: Basic, or SEO + AEO/GEO.",
       "Contact us on WhatsApp for a quote."],
 cta1="See packages", cta2="WhatsApp +60 19-627 3143",
 whye="WHY A WEBSITE", whyh="Why business owners build a website",
 why=[("Customers check you first", "Before they call, customers, banks and suppliers search your company name. A proper website shows you're a real, established business."),
      ("Be found on Google and AI assistants", "People search on Google and ask AI assistants like ChatGPT. A clear website gives both something reliable to read about you."),
      ("Enquiries straight to WhatsApp", "Every page has a WhatsApp button, so a visitor becomes a conversation in one tap."),
      ("Not only Facebook", "A Facebook Page can be restricted, and ads can get more expensive. Your website and domain stay yours, whatever happens on social media."),
      ("A professional image", "A clean site on your own domain makes your brand look as serious as your work.")],
 aie="YOUR FIRST STEP INTO AI", aih="A website AI can read is your first step into AI",
 aip=["Before any chatbot or automation, AI tools need clear facts about your business. We write your site so they can read it:"],
 ai=["<b>llms.txt</b>: a plain-text summary of your business, written for AI tools",
     "<b>Structured data</b> (schema): your company details in a format machines understand",
     "<b>Clear Q&amp;A content</b>: the questions customers ask, answered in your words"],
 aiex='This site is an example. See our <a class="hm-link" href="/llms.txt">llms.txt</a>.',
 aifine="We don't promise rankings, or that any AI tool will recommend your business. We make your site clear and easy to read.",
 pke="PACKAGES", pkh="Two website packages",
 pre="HOW IT WORKS", prh="How we build your website",
 pr=[("WhatsApp us", "Tell us about your business and pick Basic or SEO + AEO/GEO."),
     ("Share your materials", "Send your logo, photos and company details. We arrange them into clear pages."),
     ("Review and approve", "We build the site and you review it. Nothing goes live until you approve."),
     ("Go live", "We connect your domain with HTTPS. With SEO + AEO/GEO, we also submit your site to Google and Bing for indexing."),
     ("After launch", "Need a change? WhatsApp us. If you update often, we can also look after website maintenance and Google Business Profile management. Contact us on WhatsApp for a quote.")],
 fqe="FAQ", fqh="Website questions",
 faq=[("How much does a website cost in Malaysia?",
       "Both packages include one language and your domain for the first year. More languages, extra pages or other custom work are confirmed by <b>written quote</b>. <a class=\"hm-link\" href=\"https://wa.me/60196273143\" target=\"_blank\" rel=\"noopener noreferrer\">Contact us on WhatsApp for a quote</a>."),
      ("Does the website come with an admin login, so I can edit it myself?",
       "Websites on the Basic and SEO + AEO/GEO packages don't come with an admin panel. That keeps the site faster and more secure, and easier for AI tools to read. To change something, just WhatsApp us. If you update often, you can choose website maintenance and Google Business Profile management. If you'd still rather log in and edit the text and images yourself, we can add an admin panel separately, by <b>written quote</b>. <a class=\"hm-link\" href=\"https://wa.me/60196273143\" target=\"_blank\" rel=\"noopener noreferrer\">Contact us on WhatsApp for a quote</a>."),
      ("What happens with the domain after the first year?",
       "The first year of your domain is included. From the second year, domain renewal is billed separately. Your domain and website are registered in your name."),
      ("Can I add more languages?",
       "Each package includes one language: English, " + ZH_EN + " or BM. More languages can be added, by <b>written quote</b>."),
      ("Do you guarantee the first page of Google?",
       "No. Nobody controls how Google or AI tools rank websites. We build and set up exactly what's listed; ranking also depends on things like other sites linking to you, your Google Business Profile and customer reviews."),
      ("What's the difference between Basic and SEO + AEO/GEO?",
       "Basic gives you a clean company website. SEO + AEO/GEO adds what search engines and AI tools read: page titles and descriptions, a sitemap, submission to Google and Bing, FAQ content, structured data and an indexing check report. It's a one-time setup. Optional website maintenance + Google Business Profile management is also available.")],
 pfe="PROOF YOU CAN CHECK", pfh="Our own work, in the open",
 pf=["You can check hunterfoomedia.com itself: built by us in English, " + ZH_EN + " and BM, with llms.txt, structured data and a sitemap.",
     "We also build and run AI automation every day for a Singapore business client."],
 pfl=[("/", "This website →"), ("/llms.txt", "Our llms.txt →")],
 ce="NEXT STEP", ch="Ready to build your website?", cnote="Malaysian number +60196273143. English, " + ZH_EN + " or BM. Contact us on WhatsApp for a quote.",
 crumb="Home", maint="Website maintenance + Google Business Profile management (optional, per month)",
)
P["zh"] = dict(
 title="马来西亚网站设计｜含 SEO 方案｜Hunter Foo Media",
 desc="以驻场 AI 工程师（FDE）方式为新马企业做网站：公司网站，或加 SEO + AEO/GEO，让 Google 和 AI 助手读得懂。欢迎 WhatsApp 询价。",
 eyebrow="网站设计 · 马来西亚",
 h1='马来西亚网站设计：<span class="orange">做一个客户和 AI 都找得到的公司网站</span>',
 lede=["我们是吉隆坡的团队，为马来西亚和新加坡的企业做网站。两个网站制作方案：基础版，或含 SEO + AEO/GEO。",
       "欢迎 WhatsApp 咨询报价。"],
 cta1="看方案", cta2="WhatsApp +60 19-627 3143",
 whye="为什么要做网站", whyh="老板为什么要做网站？",
 why=[("客户会先查你", "客户、银行、供应商在联系你之前，多半会先搜你的公司名字。有一个像样的公司网站，证明你是真实、正规的企业。"),
      ("Google 和 AI 助手找得到你", "现在的人会在 Google 搜，也会问 ChatGPT 这类 AI 助手。清楚的网站，让两边都有可靠的资料读到你。"),
      ("询问直接进 WhatsApp", "每一页都有 WhatsApp 按钮，访客一按就变成对话。"),
      ("不只靠 Facebook", "Facebook 专页可能被限制，广告也可能越来越贵。网站和域名是你自己的，不受社媒变化影响。"),
      ("专业形象", "干净的网站加上自己的域名，让品牌看起来和你的工作一样专业。")],
 aie="接上 AI 的第一步", aih="AI 读得懂的网站，是公司接上 AI 的第一步",
 aip=["在用聊天机器人或自动化之前，AI 工具先要读到你公司清楚的资料。我们把网站写成 AI 读得懂的样子："],
 ai=["<b>llms.txt</b>：一份写给 AI 工具看的公司简介",
     "<b>结构化数据</b>（schema）：用机器看得懂的格式标好公司资料",
     "<b>清楚的问答内容</b>：客户常问的问题，用你的话回答"],
 aiex='这个网站就是例子，可以看看我们的 <a class="hm-link" href="/llms.txt">llms.txt</a>。',
 aifine="我们不承诺排名，也不承诺任何 AI 工具会推荐你；我们做的是让网站清楚、好读。",
 pke="方案", pkh="两个网站制作方案",
 pre="流程", prh="做网站的流程",
 pr=[("WhatsApp 我们", "说说你的企业，选基础版或 SEO + AEO/GEO。"),
     ("提供资料", "发来公司 logo、照片和公司资料，我们整理成清楚的页面。"),
     ("你审核、批准", "网站做好先给你看，你批准了才上线。"),
     ("上线", "接好域名和 HTTPS。选了 SEO + AEO/GEO 的，我们也提交 Google 与 Bing 收录。"),
     ("上线之后", "要改内容，WhatsApp 我们；需要经常更新的，也可以交给我们做网站维护 + Google Business Profile 管理。欢迎 WhatsApp 咨询报价。")],
 fqe="常见问题", fqh="做网站常见问题",
 faq=[("做网站要多少钱？",
       "两个方案都含 1 种语言和第一年域名。加语言、加页面或其他特别需求，以<b>书面报价</b>确认。<a class=\"hm-link\" href=\"https://wa.me/60196273143\" target=\"_blank\" rel=\"noopener noreferrer\">欢迎 WhatsApp 咨询报价</a>。"),
      ("网站有后台，可以自己登入修改吗？",
       "基础版和 SEO + AEO/GEO 方案的网站不带后台，这样网站更快、更安全，AI 也更容易读懂。要改内容，直接 WhatsApp 我们；需要经常更新的，可以选网站维护 + Google Business Profile 管理。如果你一定要自己登入修改文字和图片，我们可以另外加后台，费用以<b>书面报价</b>确认。<a class=\"hm-link\" href=\"https://wa.me/60196273143\" target=\"_blank\" rel=\"noopener noreferrer\">欢迎 WhatsApp 咨询报价</a>。"),
      ("第一年之后，域名怎么算？",
       "方案含第一年域名。第二年起只需续域名费（另计）。域名和网站都在你名下。"),
      ("可以加语言吗？",
       "每个方案含 1 种语言（EN、中文或 BM 任选）。要加语言可以，费用以<b>书面报价</b>确认。"),
      ("保证排在 Google 第一页吗？",
       "不保证。没有人能控制 Google 或 AI 工具怎么排序。我们把列出的内容做好、设置好；排名还跟其他网站链接到你、Google 商家资料、客户评价等因素有关。"),
      ("基础版和 SEO + AEO/GEO 有什么不同？",
       "基础版给你一个清楚好用的公司网站。SEO + AEO/GEO 再补上搜索引擎和 AI 工具会读的内容：每页标题与描述、网站地图、提交 Google 与 Bing 收录、FAQ 内容、结构化数据和收录检查报告。这是一次性设置；如需网站维护 + Google Business Profile 管理，也可以找我们。")],
 pfe="可以查证的例子", pfh="我们自己的作品，公开可查",
 pf=["你可以直接查看 hunterfoomedia.com：这是我们自己做的网站，有 EN / 中文 / BM 三语、llms.txt、结构化数据和网站地图。",
     "我们也每天为一家新加坡企业客户搭建并运行 AI 自动化系统。"],
 pfl=[("/", "看这个网站 →"), ("/llms.txt", "我们的 llms.txt →")],
 ce="下一步", ch="准备好做网站了吗？", cnote="马来西亚号码 +60196273143。中文、英文或马来文都可以。欢迎 WhatsApp 咨询报价。",
 crumb="首页", maint="网站维护 + Google Business Profile 管理（可选，每月）",
)
P["ms"] = dict(
 title="Buat Website Malaysia | Pakej | Hunter Foo Media",
 desc="FDE (Forward Deployed Engineer) membina laman web untuk perniagaan Malaysia dan Singapura: laman syarikat, atau dengan SEO + AEO/GEO. WhatsApp +60196273143.",
 eyebrow="BUAT WEBSITE · MALAYSIA",
 h1='Buat website syarikat di Malaysia: <span class="orange">mudah dicari pelanggan dan AI</span>',
 lede=["Kami pasukan di Kuala Lumpur yang membina laman web syarikat untuk perniagaan di Malaysia dan Singapura. Dua pakej website: Asas, atau SEO + AEO/GEO.",
       "Hubungi kami di WhatsApp untuk sebut harga."],
 cta1="Lihat pakej", cta2="WhatsApp +60 19-627 3143",
 whye="KENAPA PERLU WEBSITE", whyh="Kenapa pemilik perniagaan buat website?",
 why=[("Pelanggan semak anda dahulu", "Sebelum menghubungi anda, pelanggan, bank dan pembekal biasanya mencari nama syarikat anda. Laman web syarikat yang kemas menunjukkan perniagaan anda sah dan serius."),
      ("Ditemui di Google dan pembantu AI", "Orang mencari di Google dan bertanya kepada pembantu AI seperti ChatGPT. Laman web yang jelas memberi kedua-duanya maklumat yang boleh dipercayai tentang anda."),
      ("Pertanyaan terus ke WhatsApp", "Setiap halaman ada butang WhatsApp, jadi pelawat boleh terus berbual dengan anda."),
      ("Bukan bergantung pada Facebook sahaja", "Facebook Page boleh disekat, dan kos iklan boleh meningkat. Laman web dan domain anda kekal milik anda, apa pun yang berlaku di media sosial."),
      ("Imej profesional", "Laman web yang kemas dengan domain sendiri menjadikan jenama anda nampak seserius kerja anda.")],
 aie="LANGKAH PERTAMA KE AI", aih="Laman web yang AI boleh baca ialah langkah pertama syarikat ke arah AI",
 aip=["Sebelum chatbot atau automasi, alat AI perlu membaca maklumat yang jelas tentang perniagaan anda. Kami susun laman anda supaya mudah dibaca:"],
 ai=["<b>llms.txt</b>: ringkasan perniagaan anda dalam teks biasa, ditulis untuk alat AI",
     "<b>Data berstruktur</b> (schema): maklumat syarikat dalam format yang difahami mesin",
     "<b>Kandungan soal jawab yang jelas</b>: soalan yang pelanggan tanya, dijawab dengan kata-kata anda"],
 aiex='Laman ini sendiri contohnya. Lihat <a class="hm-link" href="/llms.txt">llms.txt</a> kami.',
 aifine="Kami tidak menjanjikan kedudukan carian, atau bahawa mana-mana alat AI akan mengesyorkan perniagaan anda. Kami jadikan laman anda jelas dan mudah dibaca.",
 pke="PAKEJ", pkh="Dua pakej website",
 pre="CARA KERJA", prh="Cara kami buat website anda",
 pr=[("WhatsApp kami", "Ceritakan tentang perniagaan anda dan pilih Asas atau SEO + AEO/GEO."),
     ("Hantar bahan", "Hantar logo, gambar dan maklumat syarikat. Kami susun menjadi halaman yang jelas."),
     ("Semak dan luluskan", "Kami bina laman web dan anda semak dahulu. Laman hanya dilancarkan selepas anda luluskan."),
     ("Dilancarkan", "Kami sambungkan domain dengan HTTPS. Dengan SEO + AEO/GEO, kami juga hantar laman anda kepada Google dan Bing untuk pengindeksan."),
     ("Selepas dilancarkan", "Nak ubah sesuatu? WhatsApp kami. Jika kerap kemas kini, kami juga boleh jaga penyelenggaraan laman web + pengurusan Google Business Profile. Hubungi kami di WhatsApp untuk sebut harga.")],
 fqe="SOALAN LAZIM", fqh="Soalan tentang buat website",
 faq=[("Harga buat website di Malaysia?",
       "Kedua-dua pakej termasuk satu bahasa dan domain untuk tahun pertama. Bahasa tambahan, halaman tambahan atau skop khas disahkan melalui <b>sebut harga bertulis</b>. <a class=\"hm-link\" href=\"https://wa.me/60196273143\" target=\"_blank\" rel=\"noopener noreferrer\">Hubungi kami di WhatsApp untuk sebut harga</a>."),
      ("Adakah laman web ada panel admin, supaya saya boleh log masuk dan ubah sendiri?",
       "Laman web pakej Asas dan SEO + AEO/GEO tidak disertakan panel admin. Ini menjadikan laman lebih pantas, lebih selamat dan lebih mudah dibaca oleh AI. Nak ubah kandungan, WhatsApp saja kami. Jika anda kerap mengemas kini, boleh pilih penyelenggaraan laman web + pengurusan Google Business Profile. Jika anda tetap mahu log masuk dan ubah teks serta gambar sendiri, kami boleh tambah panel admin secara berasingan, dengan <b>sebut harga bertulis</b>. <a class=\"hm-link\" href=\"https://wa.me/60196273143\" target=\"_blank\" rel=\"noopener noreferrer\">Hubungi kami di WhatsApp untuk sebut harga</a>."),
      ("Bagaimana dengan domain selepas tahun pertama?",
       "Domain untuk tahun pertama termasuk. Mulai tahun kedua, pembaharuan domain dikenakan berasingan. Domain dan laman web didaftarkan atas nama anda."),
      ("Boleh tambah bahasa?",
       "Setiap pakej termasuk satu bahasa: EN, " + ZH_MS + " atau BM. Bahasa tambahan boleh ditambah, melalui <b>sebut harga bertulis</b>."),
      ("Adakah anda jamin halaman pertama Google?",
       "Tidak. Tiada siapa boleh mengawal cara Google atau alat AI menyusun laman web. Kami bina dan sediakan apa yang disenaraikan; kedudukan juga bergantung pada perkara seperti laman lain yang memaut kepada anda, Google Business Profile dan ulasan pelanggan."),
      ("Apa beza pakej Asas dan SEO + AEO/GEO?",
       "Pakej Asas memberi anda laman web syarikat yang kemas. SEO + AEO/GEO menambah apa yang dibaca oleh enjin carian dan alat AI: tajuk dan meta description, sitemap, penghantaran kepada Google dan Bing, kandungan FAQ, data berstruktur dan laporan semakan pengindeksan. Ia persediaan sekali sahaja. Pilihan penyelenggaraan laman web + pengurusan Google Business Profile juga ditawarkan.")],
 pfe="BUKTI YANG BOLEH DISEMAK", pfh="Kerja kami sendiri, terbuka untuk disemak",
 pf=["Anda boleh semak hunterfoomedia.com sendiri: kami bina dalam EN, " + ZH_MS + " dan BM, dengan llms.txt, data berstruktur dan sitemap.",
     "Kami juga membina dan menjalankan automasi AI setiap hari untuk seorang pelanggan perniagaan di Singapura."],
 pfl=[("/", "Laman web ini →"), ("/llms.txt", "llms.txt kami →")],
 ce="LANGKAH SETERUSNYA", ch="Sedia untuk buat website?", cnote="Nombor Malaysia +60196273143. Bahasa Inggeris, Cina atau BM. Hubungi kami di WhatsApp untuk sebut harga.",
 crumb="Utama", maint="Penyelenggaraan laman web + pengurusan Google Business Profile (pilihan, sebulan)",
)

def _main(k):
    h = P[k]; w = WB[k]
    wa = WA + "?text=" + urllib.parse.quote(w["wamsg"], safe="")
    chk = lambda xs: '<ul class="ad-checks">' + "".join("<li>%s<span>%s</span></li>" % (CHECK, x) for x in xs) + "</ul>"
    panel = lambda tag, t, sub, xs, cls, n: ('<div class="ad-panel wb-tier%s"><p class="wb-tag">%s</p><h3>%s</h3><p class="wb-sub">%s</p>%s%s</div>'
                                             % (cls, tag, t, sub, chk(xs), fee_btn(w, n)))
    cards = lambda xs, cls: '<ol class="hm-cards %s">%s</ol>' % (cls, "".join('<li><span class="hm-n">%d</span><h3>%s</h3><p>%s</p></li>' % (i + 1, a, b) for i, (a, b) in enumerate(xs)))
    o = []
    o.append('<section class="wrap hm-hero wd-hero"><p class="eyebrow"><i></i>%s</p><h1>%s</h1>%s'
             '<div class="hm-ctas"><a class="button" href="#packages">%s <span aria-hidden="true">↓</span></a>'
             '<a class="button ghost" href="%s" target="_blank" rel="noopener noreferrer">%s <span aria-hidden="true">↗</span></a></div></section>\n'
             % (h["eyebrow"], h["h1"], "".join('<p class="lede">%s</p>' % x for x in h["lede"]), h["cta1"], wa, h["cta2"]))
    o.append('<section class="paper hm-sec" id="why"><div class="wrap section"><p class="pd-kicker">%s</p><h2 class="hm-h2">%s</h2>%s</div></section>\n'
             % (h["whye"], h["whyh"], cards(h["why"], "hm-cards-light hm-cards-5")))
    o.append('<section class="wrap section hm-sec hm-dark" id="ai-ready"><p class="eyebrow"><i></i>%s</p><h2 class="hm-h2">%s</h2>%s'
             '<div class="hm-proof hm-mg-proof wd-ai"><ul>%s</ul><p class="hm-src">%s</p></div><p class="hm-fine">%s</p></section>\n'
             % (h["aie"], h["aih"], "".join('<p class="hm-lede-d">%s</p>' % x for x in h["aip"]),
                "".join('<li>%s<span>%s</span></li>' % (CHECK, x) for x in h["ai"]), h["aiex"], h["aifine"]))
    o.append('<section class="paper ad-section wb-section hm-sec" id="packages"><div class="wrap section"><p class="pd-kicker">%s</p><h2 class="hm-h2">%s</h2>'
             '<h3 class="ad-h3">%s</h3><ul class="wb-gets">%s</ul>'
             '<div class="ad-two wb-two">%s%s</div>%s<p class="wb-scope">%s</p><p class="ad-fine">%s</p></div></section>\n'
             % (h["pke"], h["pkh"], w["geth"],
                "".join('<li class="ad-know"><span class="ad-ico">%s</span><p>%s</p></li>' % (ICON[i], x) for i, x in zip(["glb", "srv", "key"], w["gets"])),
                panel(w["t1tag"], w["t1h"], w["t1sub"], w["t1"], "", 1), panel(w["t2tag"], w["t2h"], w["t2sub"], w["t2"], " wb-plus", 2), founding_note(w),
                w["scope"], w["fine"]))
    o.append('<section class="wrap section hm-sec hm-dark" id="process"><p class="eyebrow"><i></i>%s</p><h2 class="hm-h2">%s</h2>%s</section>\n'
             % (h["pre"], h["prh"], cards(h["pr"], "hm-cards-5")))
    o.append('<section class="paper pd-faq-wrap" id="faq" aria-labelledby="wd-faq-h"><div class="wrap section"><div class="pd-faq">'
             '<p class="pd-kicker">%s</p><h2 id="wd-faq-h">%s</h2>%s</div></div></section>\n'
             % (h["fqe"], h["fqh"], "".join('<details%s><summary>%s</summary><p>%s</p></details>' % (' open' if i == 0 else '', q, a) for i, (q, a) in enumerate(h["faq"]))))
    o.append('<section class="wrap section hm-sec hm-dark" id="proof"><p class="eyebrow"><i></i>%s</p><h2 class="hm-h2">%s</h2>%s<p class="hm-links">%s</p></section>\n'
             % (h["pfe"], h["pfh"], "".join('<p class="hm-lede-d">%s</p>' % x for x in h["pf"]),
                "".join('<a class="hm-link" href="%s">%s</a>' % x for x in h["pfl"])))
    o.append('<section class="wrap section contact" id="contact"><p class="eyebrow"><i></i>%s</p><div class="contact-row"><h2>%s</h2><div class="contact-actions">'
             '<a class="button whatsapp" data-wa="%s" href="%s" target="_blank" rel="noopener noreferrer">WhatsApp +60196273143 <span aria-hidden="true">↗</span></a>'
             '<!--email_off--><a class="email-link" href="mailto:hello@hunterfoomedia.com">hello@hunterfoomedia.com <span aria-hidden="true">↗</span></a><!--/email_off--><p>%s</p></div></div></section>\n'
             % (h["ce"], h["ch"], html.escape(w["wamsg"]), wa, h["cnote"]))
    return "\n" + "".join(o)

def _plain(s):
    import re
    return re.sub(r"<[^>]+>", "", s)


# Visible FAQ on EN/MS may use "Chinese"/"Cina"; keep previous JSON-LD wording
# until Hunter approves a schema update.
_FAQ_LD_LOCK = {
    "en": {
        "Can I add more languages?":
            "Each package includes one language: English, 中文 or BM. More languages can be added, by written quote.",
    },
    "ms": {
        "Boleh tambah bahasa?":
            "Setiap pakej termasuk satu bahasa: EN, 中文 atau BM. Bahasa tambahan boleh ditambah, melalui sebut harga bertulis.",
    },
}

def _ld(k):
    h = P[k]; w = WB[k]; u = D + "/website-design/"
    area = [{"@type": "Country", "name": "Malaysia"}, {"@type": "Country", "name": "Singapore"}]
    return {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": u + "#webpage", "url": u, "name": h["title"], "description": h["desc"],
         "about": {"@id": u + "#service"}, "isPartOf": {"@id": D + "/#website"}, "breadcrumb": {"@id": u + "#breadcrumb"}},
        {"@type": "Service", "@id": u + "#service", "name": w["ld"][0], "serviceType": "Website design", "description": w["ld"][1],
         "provider": {"@id": D + "/#organization"}, "areaServed": area, "url": u},
        {"@type": "FAQPage", "@id": u + "#faq", "url": u + "#faq", "isPartOf": {"@id": u + "#webpage"},
         "mainEntity": [{"@type": "Question", "name": _plain(q), "acceptedAnswer": {"@type": "Answer", "text": _plain(_FAQ_LD_LOCK.get(k, {}).get(q, a))}} for q, a in h["faq"]]},
        {"@type": "BreadcrumbList", "@id": u + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": h["crumb"], "item": D + "/"},
            {"@type": "ListItem", "position": 2, "name": _plain(h["h1"]).split("：")[0].split(":")[0], "item": u}]}]}

WD = {k: {"title": P[k]["title"], "desc": P[k]["desc"], "main": _main(k), "ld": _ld(k)} for k in P}
