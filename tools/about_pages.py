ADDRESS = "D-1-28, Residensi Bandar Razak, Salak Selatan, 57100 Kuala Lumpur, Wilayah Persekutuan Kuala Lumpur, Malaysia"

LINE = {"en": "Hunter Foo Media is an AI agency in Kuala Lumpur.", "zh": "Hunter Foo Media 是吉隆坡的 AI agency。", "ms": "Hunter Foo Media ialah agensi AI (AI agency) di Kuala Lumpur."}

def _main(h):
    rows = "".join("<tr><th scope=\"row\">%s</th><td>%s</td></tr>" % r for r in h["rows"])
    return ('\n<section class="wrap page-intro">\n<p class="eyebrow"><i></i>%s</p>\n<h1>%s</h1>\n<p class="lede lede-line">%s</p>\n<p class="lede">%s</p>\n<p class="lede lede-fde">%s</p>\n</section>\n'
            '<section class="paper"><div class="wrap section prose">\n<h2>%s</h2>\n<table class="biz-id">%s</table>\n'
            '<h2>%s</h2>\n<p>%s</p>\n' + ABOUT_LINKS[h["_k"]] + '</div></section>\n'
            '<section class="wrap section contact" id="contact"><p class="eyebrow"><i></i>%s</p><div class="contact-row"><h2>%s</h2><div class="contact-actions">'
            '<a class="button whatsapp" href="https://wa.me/60196273143" target="_blank" rel="noopener noreferrer">WhatsApp +60196273143 <span aria-hidden="true">↗</span></a>'
            '<!--email_off--><a class="email-link" href="mailto:hello@hunterfoomedia.com">hello@hunterfoomedia.com <span aria-hidden="true">↗</span></a><!--/email_off--></div></div></section>\n'
            ) % (h["eyebrow"], h["h1"], LINE[h["_k"]], h["lede"], h["fde"], h["idh"], rows, h["founderh"], h["founder"], h["next"], h["cta"])

ABOUT_LINKS = {
 "en": '<p class="hm-links"><a class="hm-link" href="/ai-agency-kuala-lumpur/">AI agency in Kuala Lumpur →</a><a class="hm-link" href="/ai-agency-singapore/">AI agency for Singapore SMEs →</a><a class="hm-link" href="/ai-automation-malaysia/">AI automation for Malaysian SMEs →</a><a class="hm-link" href="/custom-ai-development/">Custom AI development in Malaysia →</a></p>\n',
 "zh": '<p class="hm-links"><a class="hm-link" href="/ai-agency-kuala-lumpur/">吉隆坡 AI 公司 →</a><a class="hm-link" href="/ai-agency-singapore/">为新加坡中小企业提供 AI 服务 →</a><a class="hm-link" href="/ai-automation-malaysia/">马来西亚中小企业 AI 自动化 →</a><a class="hm-link" href="/custom-ai-development/">马来西亚定制 AI 系统开发 →</a></p>\n',
 "ms": '<p class="hm-links"><a class="hm-link" href="/ai-agency-kuala-lumpur/">Agensi AI di Kuala Lumpur →</a><a class="hm-link" href="/ai-agency-singapore/">Agensi AI untuk PKS Singapura →</a><a class="hm-link" href="/ai-automation-malaysia/">Automasi AI untuk PKS Malaysia →</a><a class="hm-link" href="/custom-ai-development/">Pembangunan sistem AI di Malaysia →</a></p>\n',
}

def _rows(l):
    return [(l[0], "HF Media Solution"), (l[1], "Hunter Foo Media"), (l[2], "IP0633909-U"), (l[3], l[4]),
            (l[5], "Hunter Foo"), (l[6], '<a href="https://wa.me/60196273143">+60 19-627 3143</a>'),
            (l[7], '<!--email_off--><a href="mailto:hello@hunterfoomedia.com">hello@hunterfoomedia.com</a><!--/email_off-->'),
            (l[8], '<a href="https://www.hunterfoomedia.com/">www.hunterfoomedia.com</a>'), (l[11], ADDRESS), (l[9], l[10])]

ABOUT = {
 "en": {"title": "About HF Media Solution (IP0633909-U) | Hunter Foo Media",
        "desc": "Hunter Foo Media helps businesses stay in sync with AI — outside for customers, inside for the team. HF Media Solution (IP0633909-U), Malaysia. WhatsApp +60196273143.",
        "main": None, "d": dict(eyebrow="ABOUT", h1="Who we are", lede="Hunter Foo Media helps businesses stay in sync with AI. We bring two pieces together, serving customers on the outside and supporting your team on the inside, so your company becomes more competitive. Hunter Foo Media is the trading name of HF Media Solution, registered in Malaysia.",
        fde="We ease companies' anxiety about AI through our FDE service. We work inside the company as a forward deployed engineer, joining the external work of serving customers with the internal work of helping the team, so the company keeps pace with AI.",
        idh="Business details", rows=_rows(["Registered name", "Brand", "Business registration no. (Malaysia)", "Country of registration", "Malaysia", "Founder", "WhatsApp", "Email", "Website", "Service area", "Malaysia and Singapore (remote)", "Address"]),
        founderh="Founder", founder="Hunter Foo started as a CNC programmer in precision engineering in Singapore, then worked in sales, business development and operations across Malaysia and Singapore, including leading teams. Those years showed him how businesses actually run: they don't scale on effort alone, but on clear day-to-day systems. Since 2025 he has used AI to run his own company's daily work, and now sits with teams as a forward deployed engineer (FDE). He only offers companies in Malaysia and Singapore what he has already tested himself — to ease their anxiety about AI and help them keep pace with it.", next="CONTACT", cta="Get in touch")},
 "zh": {"title": "关于我们｜HF Media Solution (IP0633909-U)｜Hunter Foo Media",
        "desc": "Hunter Foo Media 帮企业和 AI 同步：对外服务客户，对内帮团队做事。HF Media Solution（IP0633909-U）。WhatsApp +60196273143。",
        "main": None, "d": dict(eyebrow="关于我们", h1="我们是谁", lede="Hunter Foo Media 帮企业和 AI 同步。我们把对外和对内两块拼图拼在一起：对外服务客户，对内帮团队做事，让公司成为更有竞争力的企业。Hunter Foo Media 是 HF Media Solution 的经营品牌，在马来西亚注册。",
        fde="我们通过驻场 AI 工程师（FDE，Forward Deployed Engineer）服务，解决企业对 AI 的焦虑：进到公司里面一起做，把对外（服务客户）和对内（帮团队做事）接起来，让企业跟上 AI 的脚步。",
        idh="商业资料", rows=_rows(["注册名称", "品牌", "马来西亚商业注册号", "注册国家", "马来西亚", "创办人", "WhatsApp", "电邮", "网站", "服务地区", "马来西亚与新加坡（远程）", "地址"]),
        founderh="创办人", founder="Hunter Foo 最早在新加坡做精密工程的 CNC 编程，后来在新马做过销售、业务拓展和运营，也带过团队。这些年让他看清企业实际怎么运转：事情要做成，靠的不是更拼，而是把日常流程理清楚。2025 年起，他把 AI 用进自己公司的日常工作；现在以驻场 AI 工程师（FDE）的方式进到企业里一起做，只把亲自跑通过的做法带给新马的企业，帮企业跟上 AI 的脚步。", next="联系", cta="和我们聊聊")},
 "ms": {"title": "Tentang HF Media Solution (IP0633909-U) | Hunter Foo Media",
        "desc": "Hunter Foo Media membantu perniagaan seiring dengan AI — luar untuk pelanggan, dalam untuk pasukan. HF Media Solution (IP0633909-U). WhatsApp +60196273143.",
        "main": None, "d": dict(eyebrow="TENTANG KAMI", h1="Siapa kami", lede="Hunter Foo Media membantu perniagaan bergerak seiring dengan AI. Kami menyatukan dua kepingan, iaitu melayani pelanggan di luar dan membantu pasukan di dalam, supaya syarikat anda menjadi lebih berdaya saing. Hunter Foo Media ialah jenama dagangan HF Media Solution, perniagaan berdaftar di Malaysia.",
        fde="Kami meredakan keresahan syarikat terhadap AI melalui perkhidmatan FDE kami. Kami bekerja di dalam syarikat sebagai jurutera AI yang ditempatkan di tapak (forward deployed engineer / FDE), menyatukan bahagian luaran (melayan pelanggan) dan bahagian dalaman (membantu pasukan), supaya syarikat mengikuti rentak AI.",
        idh="Maklumat perniagaan", rows=_rows(["Nama berdaftar", "Jenama", "No. pendaftaran perniagaan (Malaysia)", "Negara pendaftaran", "Malaysia", "Pengasas", "WhatsApp", "E-mel", "Laman web", "Kawasan servis", "Malaysia dan Singapura (jarak jauh)", "Alamat"]),
        founderh="Pengasas", founder="Hunter Foo bermula sebagai pengaturcara CNC dalam kejuruteraan ketepatan di Singapura, kemudian bekerja dalam jualan, pembangunan perniagaan dan operasi di Malaysia dan Singapura, termasuk mengetuai pasukan. Pengalaman itu mengajarnya bagaimana perniagaan benar-benar beroperasi: syarikat tidak berkembang hanya dengan lebih berusaha, tetapi dengan sistem harian yang jelas. Sejak 2025 beliau menggunakan AI dalam kerja harian syarikatnya sendiri, dan kini bekerja bersama pasukan sebagai jurutera AI yang ditempatkan di tapak (FDE). Beliau hanya menawarkan kepada syarikat di Malaysia dan Singapura apa yang telah diujinya sendiri — untuk meredakan keresahan terhadap AI dan membantu mereka mengikuti rentaknya.", next="HUBUNGI", cta="Bercakap dengan kami")},
}
for _k, v in ABOUT.items():
    v["main"] = _main(dict(v["d"], _k=_k))
