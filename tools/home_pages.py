# Homepage (EN / ZH / MS). Copy written natively per language.
# Rules: no timelines, no ranking or AI-recommendation promises, no invented clients/testimonials/portfolio,
# contact line points to WhatsApp for a quote; website packages come from products_pages.WB.
from products_pages import WB, CHECK, PRODUCTS, fee_btn, founding_note
from articles_pages import ARTICLES, DATE_FMT

WA = "https://wa.me/60196273143"
D = "https://www.hunterfoomedia.com"

H = {}
H["en"] = dict(
 title="AI agency in Malaysia & Singapore | Websites AI can read, lead automation | Hunter Foo Media",
 desc="Hunter Foo Media helps businesses in Malaysia and Singapore stay in sync with AI — serving customers outside and supporting the team inside. WhatsApp +60196273143.",
 eyebrow="AI FOR BUSINESSES · MALAYSIA &amp; SINGAPORE",
 h1='Helping businesses in Malaysia <span class="orange">evolve with AI</span>',
 part_out_k="Outside", part_out="serving customers",
 part_in_k="Inside", part_in="supporting your team",
 pos="We ease your company's anxiety about AI and help you keep pace with AI",
 fde_in="We work inside companies as a Forward Deployed Engineer (FDE), joining teams in Malaysia and Singapore.",
 fde="We join the outside and inside pieces: serving customers, and helping your team.",
 img_alt="3D company cutaway: HFM AI linking outward Website, Marketing, Customer Service and inward Manager, Clerk, PA",
 cta1="See how we help the team", cta_wa="WhatsApp us", cta2="WhatsApp +60 19-627 3143",
 s1e="STEP 1 · WEBSITE", s1h="Start with a website that Google and AI can read.",
 s1p=["A readable website is often the first step into AI. Details confirmed in writing."],
 more="Website design details →",
 exh="This site is our first example", exsub="Everything below is live on hunterfoomedia.com today. Check it yourself:",
 ex=[('<a href="/llms.txt">llms.txt</a>', "a plain-text summary of who we are and what we offer, written for AI tools"),
     ('<a href="__EN__">English</a>, <a href="__ZH__" lang="zh-Hans">中文</a> and <a href="__MS__">BM</a>', "three language versions, linked to each other with hreflang tags"),
     ("Structured data", "schema.org markup for our company, services, FAQ and notes"),
     ('<a href="/sitemap.xml">sitemap.xml</a>', "every page in all three languages, listed for search engines"),
     ("IndexNow", "a key in place, so we can tell search engines such as Bing when a page changes")],
 s2e="STEP 2 · LEAD AUTOMATION", s2h="Then automate how you find and follow up leads.",
 s2p="It runs every day for a Singapore business client. The same steps work for any business that lives on leads.",
 s2=[("Find leads", "Build a list of potential customers who fit what you sell."),
     ("Fill in contact details", "Add missing phone numbers and email addresses to each lead."),
     ("Email follow-up", "Follow-up emails go out from your own account, so no lead is forgotten."),
     ("Filter the funnel", "Sort leads by how ready they are, so your team talks to the right people first.")],
 proofh="In daily use for a Singapore business client",
 proof=[("22", "candidates processed end-to-end: registration → resume → job recommendations"), ("49", "candidate-to-job recommendations generated")],
 proofsrc="From internal records, as of 12 October 2026.",
 s2link="Read the case study →", s2fee="Automation fees are agreed in a written quote before we start.",
 s3e="STEP 3 · CLOSE ON WHATSAPP", s3h="Close the conversation on WhatsApp.",
 s3p=["In Malaysia and Singapore, many customers would rather send a WhatsApp than fill in a form. A WhatsApp digital employee answers the common questions the way your best staff would and tags every chat, so your team knows who to follow up.",
      "A person stays in charge of every decision that matters, and you approve every message template before it goes live."],
 s3link="Try the WhatsApp Digital Employee demo →",
 aie="SEE AI AT WORK", aih="New to AI? Try it in your browser", aip="Three live demos with made-up sample data. Nothing is sent anywhere.", aitry="Try the demo →",
 ne="NOTES", nh="Latest notes", nall="All notes →",
 fe="FOUNDER", fh="Hunter Foo", frole="Founder, Hunter Foo Media",
 fp=["I started as a CNC programmer in precision engineering in Singapore, then worked in sales, business development and operations across Malaysia and Singapore, including leading teams. Those years showed me how businesses actually run: they don't scale on effort alone, but on clear day-to-day systems.",
     "Since 2025 I've used AI to run my own company's daily work, and now I sit with teams as a forward deployed engineer (FDE). I only offer companies in Malaysia and Singapore what I have already tested myself — to ease their anxiety about AI and help them keep pace with it."],
 falt="Portrait of Hunter Foo", fmore="More about us →",
 ce="NEXT STEP", ch="Tell us about your business", cnote="Malaysian number +60196273143. English, Chinese or BM. Contact us on WhatsApp for a quote.",
 wamsg="Hi Hunter, I'd like to ask about a website / AI for my business.\nMy business: __\nWebsite now (link or none): __",


 # v8 dual sides + slim flow + bottom links
 out_tag="OUTWARD", out_h="Serve customers",
 out=[("Website", "Update pages so Google and AI assistants can understand them"),
      ("Marketing", "Prepare social posts — published only after you approve"),
      ("Customer Service", "Answer common questions first; complex ones go to a person")],
 in_tag="INWARD", in_h="Help the team",
 in_=[("Clerk", "Organise and archive files"),
      ("Manager", "Follow up staff tasks and reminders"),
      ("PA", "Sort email and draft replies for you to confirm")],
 web_early="Need a company website? See packages ↓",
 flow_e="HOW IT LANDS", flow_h="Lead flow and closing can use AI too",
 flow_p="Finding leads, follow-ups, WhatsApp replies — AI takes the repetitive part; a person still approves before anything goes out. Fees by written quote.",
 flow_chips=["Find leads & fill contacts", "Email follow-up", "WhatsApp answers common Qs", "Human approval before send"],
 founder_link="Meet Hunter →", notes_link="Latest notes →",
 pkg_kicker="SUPPORTING · WEBSITE", pkg_h="Need a clear company website first?",
 # Hero jump links + 业务 (Business, external) / 管理 (Management, internal) areas
 stepsnav=[('#business', 'Business'),
     ('#website', '1 · Website'),
     ('#automation', '2 · Lead automation'),
     ('#whatsapp', '3 · Close on WhatsApp'),
     ('#management', 'Management')],
 bge='BUSINESS · EXTERNAL',
 bgh='Business: win customers.',
 bgp='Three steps that face your customers: get found, follow up leads, close the sale.',
 mge='MANAGEMENT · INTERNAL',
 mgh='Management: run the back office.',
 mgp='Behind every sale is internal work: reports, assignments, paperwork, team updates and approvals. AI takes the repetitive part. Your team still signs off on what matters.',
 mg=[('Reports', 'Daily and weekly reports, pulled together from your own sheets and systems.'),
     ('Matching &amp; assignments', 'Send the right job, case or customer to the right person.'),
     ('Document processing', 'Turn incoming files, forms and resumes into clean, consistent documents.'),
     ('Team workflows &amp; daily summaries', "Everyone sees what's done, what's waiting and what's next."),
     ('Approval queue', 'Drafts wait in a queue. A person approves them before anything goes out.')],
 mgproofh='In daily use: the system we run for a Singapore business client',
 mgproof=["New candidates' resumes are prepared automatically, in one consistent format.",
     'Each candidate is matched against the open job orders.',
     'A daily progress report goes to the team.',
     "Every outbound message waits for a person's approval before it is sent."],
 mgnote='The 22 candidates and 49 matches above came through this system.',
 mglink='See the recruitment matching demo →',
 mgfee='Fees: <b>Written quote</b>, agreed before we start.',
)
H["zh"] = dict(
 title="马来西亚与新加坡的 AI Agency｜AI 读得懂的网站与获客自动化｜Hunter Foo Media",
 desc="Hunter Foo Media 帮企业和 AI 同步：对外服务客户，对内帮团队做事，让公司跟上市场和科技的变化。WhatsApp +60196273143。",
 eyebrow="企业 AI · 马来西亚与新加坡",
 h1='帮新马企业<span class="orange">跟上 AI</span>',
 part_out_k="对外", part_out="服务客户",
 part_in_k="对内", part_in="帮团队",
 pos="解决企业对 AI 的焦虑，帮你跟上 AI 的脚步",
 fde_in="我们以驻场 AI 工程师（Forward Deployed Engineer，FDE）的方式，进到新马企业里一起做。",
 fde="对外服务客户，对内帮团队做事，把两块拼图拼在一起。",
 img_alt="公司 3D 剖面图：HFM AI 连接对外 Website、Marketing、Customer Service，以及对内 Manager、Clerk、PA",
 cta1="看看怎么帮团队", cta_wa="WhatsApp 我们", cta2="WhatsApp +60 19-627 3143",
 s1e="第一步 · 网站", s1h="先有一个 Google 和 AI 都读得懂的网站。",
 s1p=["可读的网站常常是接上 AI 的第一步。详情与报价以书面为准。"],
 more="网站设计详情 →",
 exh="这个网站，就是我们的第一个例子", exsub="下面每一项，现在都在 hunterfoomedia.com 上运行，你可以自己点开看：",
 ex=[('<a href="/llms.txt">llms.txt</a>', "一份写给 AI 工具看的纯文字简介：我们是谁、提供什么"),
     ('<a href="__EN__">English</a>、<a href="__ZH__">中文</a>、<a href="__MS__">BM</a>', "三个语言版本，用 hreflang 标签互相对应"),
     ("结构化数据", "公司、服务、常见问题和笔记，都有 schema.org 标记"),
     ('<a href="/sitemap.xml">sitemap.xml</a>', "三种语言的每一页，都列给搜索引擎"),
     ("IndexNow", "已设好密钥，页面更新时可以通知 Bing 等搜索引擎")],
 s2e="第二步 · 获客自动化", s2h="再把找客户、跟进客户自动化。",
 s2p="这套流程每天为一家新加坡企业客户运行。靠线索吃饭的企业，都可以用同样的步骤。",
 s2=[("找线索", "整理出一份符合你目标客户的潜在客户名单。"),
     ("补齐联系资料", "帮每条线索补上缺少的电话和电邮。"),
     ("电邮跟进", "跟进电邮从你自己的账号发出，不会漏掉任何一条线索。"),
     ("筛选漏斗", "按客户的成熟度分类，让团队先跟最有机会的人谈。")],
 proofh="每天在用：一家新加坡企业客户",
 proof=[("22", "位候选人走完整个自动流程：登记 → 履历 → 推荐职位"), ("49", "条候选人与职位的匹配推荐")],
 proofsrc="数据来自内部记录，截至 2026 年 10 月 12 日。",
 s2link="看完整案例 →", s2fee="自动化的费用，开工前以书面报价确认。",
 s3e="第三步 · WhatsApp 成交", s3h="最后，在 WhatsApp 上谈成。",
 s3p=["在马来西亚和新加坡，很多客户宁可发 WhatsApp，也不想填表格。WhatsApp 数字员工会像你最好的同事一样回答常见问题，并给每个对话贴好标签，团队一看就知道该跟进谁。",
      "重要的决定始终由人来做；每一条对外的话术模板，都要你批准后才上线。"],
 s3link="试试 WhatsApp 数字员工演示 →",
 aie="看 AI 怎么干活", aih="还不熟悉 AI？直接在浏览器里试", aip="三个在线演示，用的全是虚构的示例资料，不会发送任何东西。", aitry="打开演示 →",
 ne="笔记", nh="最新笔记", nall="全部笔记 →",
 fe="创办人", fh="Hunter Foo", frole="Hunter Foo Media 创办人",
 fp=["我最早在新加坡做精密工程的 CNC 编程，后来在新马做过销售、业务拓展和运营，也带过团队。这些年让我看清企业实际怎么运转：事情要做成，靠的不是更拼，而是把日常流程理清楚。",
     "2025 年起，我把 AI 用进自己公司的日常工作；现在以驻场 AI 工程师（FDE）的方式进到企业里一起做，只把亲自跑通过的做法带给新马的企业，帮企业跟上 AI 的脚步。"],
 falt="Hunter Foo 肖像", fmore="了解更多 →",
 ce="下一步", ch="跟我们说说你的企业", cnote="马来西亚号码 +60196273143。中文、英文或马来文都可以。欢迎 WhatsApp 咨询报价。",
 wamsg="你好 Hunter，我想了解网站 / AI 方案。\n我做的是：＿＿\n现在的网站（链接或没有）：＿＿",


 # v8 dual sides + slim flow + bottom links
 out_tag="对外", out_h="服务客户",
 out=[("Website", "更新网页，让 Google 和 AI 助手读得懂"),
      ("Marketing", "准备社交媒体内容，你批准后才发布"),
      ("Customer Service", "先回常见询问，复杂的转真人")],
 in_tag="对内", in_h="帮团队做事",
 in_=[("Clerk", "整理和归档文件"),
      ("Manager", "跟进员工任务和提醒"),
      ("PA", "分类电邮、拟好回复给你确认")],
 web_early="需要公司网站？看套餐 ↓",
 flow_e="怎么落地", flow_h="获客与成交，也可以接上 AI",
 flow_p="找线索、跟进、WhatsApp 回复——重复的部分交给 AI，发出前仍由人批准。费用书面报价。",
 flow_chips=["找线索 & 补联系方式", "电邮跟进", "WhatsApp 先答常见问题", "人审批后再发出"],
 founder_link="认识 Hunter →", notes_link="最新笔记 →",
 pkg_kicker="支撑服务 · 网站", pkg_h="需要先有一个清楚的公司网站？",
 # Hero jump links + 业务 (Business, external) / 管理 (Management, internal) areas
 stepsnav=[('#business', '业务'),
     ('#website', '1 · 网站'),
     ('#automation', '2 · 获客自动化'),
     ('#whatsapp', '3 · WhatsApp 成交'),
     ('#management', '管理')],
 bge='业务 · 对外',
 bgh='业务：把客户赢进来。',
 bgp='这三步都面向客户：让客户找到你、跟进线索、把单谈成。',
 mge='管理 · 对内',
 mgh='管理：后台的活，交给 AI 分担。',
 mgp='每一单生意背后，都有一堆内部工作：做报表、分派任务、整理文件、更新团队进度、走审批。重复的部分交给 AI，重要的事仍由你的团队签核。',
 mg=[('报表', '从你自己的表格和系统里，整理出每日、每周报表。'),
     ('匹配与分派', '把合适的职位、案件或客户，派给合适的人。'),
     ('文件处理', '把收到的文件、表格和简历，整理成格式统一的文档。'),
     ('团队流程与每日汇总', '每个人都清楚：哪些做完了、哪些在等、下一步做什么。'),
     ('审批队列', '草稿先进队列，经人批准后才发出。')],
 mgproofh='每天在用：为一家新加坡企业客户运行的系统',
 mgproof=['新候选人的简历，自动整理成统一格式。',
     '每位候选人自动对照现有职位单进行匹配。',
     '每天自动发进度报告给团队。',
     '每一条对外发出的信息，都要先经人批准。'],
 mgnote='上面的 22 位候选人、49 条匹配，就是这套系统处理的。',
 mglink='看招聘匹配演示 →',
 mgfee='费用：<b>书面报价</b>，开工前确认。',
)
H["ms"] = dict(
 title="Agensi AI di Malaysia & Singapura | Laman web yang AI boleh baca, automasi prospek | Hunter Foo Media",
 desc="Hunter Foo Media membantu perniagaan di Malaysia dan Singapura seiring dengan AI — melayan pelanggan di luar dan bantu pasukan di dalam. WhatsApp +60196273143.",
 eyebrow="AI UNTUK PERNIAGAAN · MALAYSIA &amp; SINGAPURA",
 h1='Membantu perniagaan di Malaysia <span class="orange">seiring dengan AI</span>',
 part_out_k="Di luar", part_out="melayan pelanggan",
 part_in_k="Di dalam", part_in="bantu pasukan",
 pos="Kami meredakan keresahan syarikat anda terhadap AI, dan membantu anda mengikuti rentak AI",
 fde_in="Kami bekerja di dalam syarikat sebagai jurutera AI yang ditempatkan di tapak (Forward Deployed Engineer, FDE), bersama pasukan di Malaysia dan Singapura.",
 fde="Kami menyatukan kepingan luar dan dalam: melayan pelanggan, dan membantu pasukan.",
 img_alt="Keratan 3D syarikat: AI HFM menghubungkan Website, Marketing, Customer Service di luar dan Manager, Clerk, PA di dalam",
 cta1="Lihat cara bantu pasukan", cta_wa="WhatsApp kami", cta2="WhatsApp +60 19-627 3143",
 s1e="LANGKAH 1 · LAMAN WEB", s1h="Mula dengan laman web yang Google dan AI boleh baca.",
 s1p=["Laman yang mudah dibaca sering langkah pertama ke AI. Butiran disahkan secara bertulis."],
 more="Butiran buat website →",
 exh="Laman ini contoh pertama kami", exsub="Semua di bawah sudah berjalan di hunterfoomedia.com hari ini. Semak sendiri:",
 ex=[('<a href="/llms.txt">llms.txt</a>', "ringkasan teks biasa tentang siapa kami dan apa yang kami tawarkan, ditulis untuk alat AI"),
     ('<a href="__EN__">English</a>, <a href="__ZH__" lang="zh-Hans">中文</a> dan <a href="__MS__">BM</a>', "tiga versi bahasa, dipautkan antara satu sama lain dengan tag hreflang"),
     ("Data berstruktur", "markup schema.org untuk syarikat, servis, FAQ dan catatan kami"),
     ('<a href="/sitemap.xml">sitemap.xml</a>', "setiap halaman dalam ketiga-tiga bahasa, disenaraikan untuk enjin carian"),
     ("IndexNow", "kunci sudah dipasang, supaya kami boleh maklumkan enjin carian seperti Bing apabila halaman berubah")],
 s2e="LANGKAH 2 · AUTOMASI PROSPEK", s2h="Kemudian, automasikan cara anda cari dan susul prospek.",
 s2p="Sistem ini berjalan setiap hari untuk seorang pelanggan perniagaan di Singapura. Langkah yang sama sesuai untuk mana-mana perniagaan yang bergantung pada prospek.",
 s2=[("Cari prospek", "Bina senarai bakal pelanggan yang sesuai dengan apa yang anda jual."),
     ("Lengkapkan maklumat hubungan", "Tambah nombor telefon dan e-mel yang tiada untuk setiap prospek."),
     ("Susulan e-mel", "E-mel susulan dihantar dari akaun anda sendiri, jadi tiada prospek yang terlepas."),
     ("Tapis corong jualan", "Susun prospek mengikut tahap kesediaan, supaya pasukan anda bercakap dengan orang yang betul dahulu.")],
 proofh="Digunakan setiap hari untuk seorang pelanggan perniagaan di Singapura",
 proof=[("22", "calon diproses sepenuhnya: pendaftaran → resume → cadangan kerja"), ("49", "cadangan padanan calon dengan kerja dijana")],
 proofsrc="Daripada rekod dalaman, setakat 12 Oktober 2026.",
 s2link="Baca kajian kes →", s2fee="Yuran automasi dipersetujui dalam sebut harga bertulis sebelum mula.",
 s3e="LANGKAH 3 · TUTUP JUALAN DI WHATSAPP", s3h="Tutup perbualan di WhatsApp.",
 s3p=["Di Malaysia dan Singapura, ramai pelanggan lebih suka hantar WhatsApp daripada isi borang. Pekerja digital WhatsApp menjawab soalan biasa seperti staf terbaik anda dan melabel setiap perbualan, jadi pasukan anda tahu siapa perlu disusul.",
      "Setiap keputusan penting tetap dibuat oleh manusia, dan anda luluskan setiap templat mesej sebelum ia digunakan."],
 s3link="Cuba demo Pekerja Digital WhatsApp →",
 aie="LIHAT AI BEKERJA", aih="Baru dengan AI? Cuba terus dalam pelayar anda", aip="Tiga demo langsung dengan data contoh rekaan. Tiada apa-apa yang dihantar ke mana-mana.", aitry="Cuba demo →",
 ne="CATATAN", nh="Catatan terkini", nall="Semua catatan →",
 fe="PENGASAS", fh="Hunter Foo", frole="Pengasas, Hunter Foo Media",
 fp=["Saya bermula sebagai pengaturcara CNC dalam kejuruteraan ketepatan di Singapura, kemudian bekerja dalam jualan, pembangunan perniagaan dan operasi di Malaysia dan Singapura, termasuk mengetuai pasukan. Pengalaman itu mengajar saya bagaimana perniagaan benar-benar beroperasi: syarikat tidak berkembang hanya dengan lebih berusaha, tetapi dengan sistem harian yang jelas.",
     "Sejak 2025 saya menggunakan AI dalam kerja harian syarikat saya sendiri, dan kini bekerja bersama pasukan sebagai jurutera AI yang ditempatkan di tapak (FDE). Saya hanya menawarkan kepada syarikat di Malaysia dan Singapura apa yang telah saya uji sendiri — untuk meredakan keresahan terhadap AI dan membantu mereka mengikuti rentaknya."],
 falt="Potret Hunter Foo", fmore="Lagi tentang kami →",
 ce="LANGKAH SETERUSNYA", ch="Ceritakan tentang perniagaan anda", cnote="Nombor Malaysia +60196273143. Bahasa Inggeris, Cina atau BM. Hubungi kami di WhatsApp untuk sebut harga.",
 wamsg="Hai Hunter, saya nak tanya tentang laman web / AI untuk perniagaan saya.\nBisnes saya: __\nLaman web sekarang (pautan atau tiada): __",


 # v8 dual sides + slim flow + bottom links
 out_tag="LUARAN", out_h="Layan pelanggan",
 out=[("Website", "Kemas kini laman supaya Google dan pembantu AI faham"),
      ("Marketing", "Sedia kandungan sosial — diterbit selepas anda luluskan"),
      ("Customer Service", "Jawab soalan biasa dahulu; yang kompleks kepada orang")],
 in_tag="DALAMAN", in_h="Bantu pasukan",
 in_=[("Clerk", "Susun dan arkib fail"),
      ("Manager", "Susuli tugas dan peringatan kakitangan"),
      ("PA", "Isih e-mel dan draf balasan untuk anda sahkan")],
 web_early="Perlukan laman syarikat? Lihat pakej ↓",
 flow_e="CARA DILAKSANAKAN", flow_h="Aliran prospek dan tutup jualan juga boleh guna AI",
 flow_p="Cari prospek, susulan, balasan WhatsApp — AI ambil yang berulang; manusia masih luluskan sebelum apa-apa keluar. Yuran melalui sebut harga bertulis.",
 flow_chips=["Cari prospek & lengkapkan kontak", "Susulan e-mel", "WhatsApp jawab soalan biasa", "Kelulusan manusia sebelum hantar"],
 founder_link="Kenali Hunter →", notes_link="Catatan terkini →",
 pkg_kicker="SOKONGAN · LAMAN WEB", pkg_h="Perlukan laman syarikat yang jelas dahulu?",
 # Hero jump links + 业务 (Business, external) / 管理 (Management, internal) areas
 stepsnav=[('#business', 'Perniagaan'),
     ('#website', '1 · Laman web'),
     ('#automation', '2 · Automasi prospek'),
     ('#whatsapp', '3 · Tutup jualan di WhatsApp'),
     ('#management', 'Pengurusan')],
 bge='PERNIAGAAN · LUARAN',
 bgh='Perniagaan: dapatkan pelanggan.',
 bgp='Tiga langkah yang berdepan dengan pelanggan: mudah ditemui, susul prospek, tutup jualan.',
 mge='PENGURUSAN · DALAMAN',
 mgh='Pengurusan: lancarkan operasi dalaman.',
 mgp='Di sebalik setiap jualan ada kerja dalaman: laporan, agihan tugas, dokumen, kemas kini pasukan dan kelulusan. AI ambil alih bahagian yang berulang. Perkara penting tetap diluluskan oleh pasukan anda.',
 mg=[('Laporan', 'Laporan harian dan mingguan, disusun daripada sheet dan sistem anda sendiri.'),
     ('Padanan &amp; agihan tugas', 'Hantar kerja, kes atau pelanggan yang betul kepada orang yang betul.'),
     ('Pemprosesan dokumen', 'Fail, borang dan resume yang masuk disusun menjadi dokumen yang kemas dan seragam.'),
     ('Aliran kerja pasukan &amp; ringkasan harian', 'Semua orang tahu apa yang sudah siap, apa yang menunggu dan apa seterusnya.'),
     ('Barisan kelulusan', 'Draf menunggu dalam barisan. Seorang manusia meluluskannya sebelum apa-apa dihantar.')],
 mgproofh='Digunakan setiap hari: sistem yang kami jalankan untuk seorang pelanggan perniagaan di Singapura',
 mgproof=['Resume calon baharu disediakan secara automatik dalam satu format yang seragam.',
     'Setiap calon dipadankan dengan pesanan kerja yang masih dibuka.',
     'Laporan kemajuan harian dihantar kepada pasukan.',
     'Setiap mesej keluar menunggu kelulusan manusia sebelum dihantar.'],
 mgnote='22 calon dan 49 padanan di atas diproses melalui sistem ini.',
 mglink='Lihat demo padanan rekrutmen →',
 mgfee='Yuran: <b>Sebut harga bertulis</b>, dipersetujui sebelum mula.',
)

import urllib.parse, html

# Homepage FAQ is REQUIRED and must not be removed (Hunter's rule 2026-11-16).
# Visible <details> list + FAQPage JSON-LD, all three languages. Keep ~6 Q&As
# aligned with current positioning; no prices (point to WhatsApp for a quote).
ZH_ = '<span lang="zh-Hans">中文</span>'
RANKING_QA = {
 "en": ("Do you guarantee Google rankings or AI recommendations?",
        "No. We tell you exactly what we build and set up; ranking and citation are up to search engines and AI tools."),
 "zh": ("保证 Google 排名或 AI 推荐吗？",
        "不保证。我们只把做什么、设置什么写清楚；怎么排序、引用由搜索引擎和 AI 工具决定。"),
 "ms": ("Adakah anda jamin kedudukan Google atau cadangan AI?",
        "Tidak. Kami beritahu dengan jelas apa yang kami bina dan sediakan; kedudukan dan petikan terserah kepada enjin carian dan alat AI."),
}
HFAQ = {}
HFAQ["en"] = dict(kicker="FAQ", h="Common questions", qa=[
 ("What does Hunter Foo Media do?",
  "We help businesses in Malaysia and Singapore with AI automation. We ease your company's anxiety about AI and help you keep pace with AI: we advise where AI fits, what to do first and how, and can implement it with you if you want."),
 ("How do you work with a company?",
  "We work in an embedded, advisory style. We learn how your business and team work, then recommend where AI fits and what to do first. Hands-on implementation is optional; you can start with advice only. There is one consulting meeting a month."),
 ('What is a Forward Deployed Engineer (FDE)?',
  'A Forward Deployed Engineer (FDE) works inside the company, rather than selling a software package from the outside. We first learn how your business and team actually run, then advise where AI fits, what to do first and how to do it. That is how Hunter Foo Media works with businesses in Malaysia and Singapore: you can start with advice only, and hands-on implementation is optional. <a class="hm-link" href="#stages">See the four stages</a>.'),
 ("How much does it cost?",
  "It depends on the scope. <a class=\"hm-link\" href=\"https://wa.me/60196273143\" target=\"_blank\" rel=\"noopener noreferrer\">Contact us on WhatsApp for a quote</a>."),
 ("Will AI send messages to my customers without my approval?",
  "No. Outbound message templates need your approval first. Drafts wait in a queue until a person approves them."),
 ('Is Hunter Foo Media an AI agency in Kuala Lumpur?',
  'Yes. Hunter Foo Media is an AI agency based in Kuala Lumpur (Salak Selatan) and works with SMEs in Malaysia and Singapore. <a class="hm-link" href="/ai-agency-kuala-lumpur/">AI agency in Kuala Lumpur</a>.'),
 ('Do you provide AI automation for SMEs in Malaysia?',
  'Yes. We help Malaysian SMEs automate routine work such as WhatsApp enquiries, orders and follow-ups, and your staff approve anything that goes to customers. <a class="hm-link" href="/ai-automation-malaysia/">AI automation for Malaysian SMEs</a>.'),
 ('Can I hire a Forward Deployed AI engineer in Malaysia?',
  'Yes. Hunter Foo Media works with businesses in Malaysia as a Forward Deployed Engineer (FDE). We learn how your team works, then advise where AI fits and what to do first. You can start with advice only. <a class="hm-link" href="/notes/what-is-a-forward-deployed-engineer/">Bosses ask if they should hire an AI engineer</a>.'),
 RANKING_QA["en"],
 ("Where are you based, and how do I contact you?",
  "We are based in Kuala Lumpur and work with businesses across Malaysia and Singapore, mostly online. WhatsApp +60 19-627 3143 or email <!--email_off-->hunter@hunterfoomedia.com<!--/email_off-->."),
])
HFAQ["zh"] = dict(kicker="常见问题", h="你可能想问的", qa=[
 ("Hunter Foo Media 是做什么的？",
  "我们为马来西亚与新加坡的企业做 AI 自动化。解决企业对 AI 的焦虑，帮你跟上 AI 的脚步：先建议哪里适合用 AI、先做什么、怎么做；落地执行是可选的。"),
 ("你们怎么和一家企业合作？",
  "我们用驻场式顾问的方式：先了解你的业务和团队，再建议哪里适合用 AI、先做什么。落地执行是可选的，也可以先只做顾问。每月一次顾问会议。"),
 ('什么是驻场 AI 工程师（FDE）？',
  '驻场 AI 工程师（Forward Deployed Engineer，FDE）是进到企业里一起做的工程师，不是站在外面卖一套软件。我们先了解你的业务和团队怎么运转，再判断哪里适合用 AI、先做什么、怎么做。Hunter Foo Media 用这种方式服务新马企业：可以先只做顾问，落地执行是可选的。<a class="hm-link" href="#stages">看这四个阶段</a>。'),
 ("怎么收费？",
  "要看范围。<a class=\"hm-link\" href=\"https://wa.me/60196273143\" target=\"_blank\" rel=\"noopener noreferrer\">欢迎 WhatsApp 询价</a>。"),
 ("AI 会不经我同意就发信息给客户吗？",
  "不会。对外话术要你批准后才上线；草稿先进审批队列，经人批准后才发出。"),
 ('Hunter Foo Media 是吉隆坡的 AI agency 吗？',
  '是。Hunter Foo Media 是位于吉隆坡 Salak Selatan 的 AI agency，服务新马中小企业。<a class="hm-link" href="/ai-agency-kuala-lumpur/">吉隆坡 AI 公司</a>。'),
 ('你们为马来西亚中小企业做 AI 自动化吗？',
  '做。我们帮马来西亚中小企业把 WhatsApp 咨询、订单和客户跟进等重复工作交给 AI 处理，发给客户的内容由你的员工批准。<a class="hm-link" href="/ai-automation-malaysia/">马来西亚中小企业 AI 自动化</a>。'),
 ('可以在马来西亚请驻场 AI 工程师（FDE）吗？',
  '可以。Hunter Foo Media 以驻场 AI 工程师（FDE）的方式服务马来西亚企业：先了解团队怎么做事，再建议哪里适合用 AI、先做什么。可以先只做顾问。<a class="hm-link" href="/notes/what-is-a-forward-deployed-engineer/">老板问我要不要请一个 AI 工程师</a>。'),
 RANKING_QA["zh"],
 ("你们在哪里？怎么联系？",
  "我们在吉隆坡，服务马来西亚与新加坡的企业，大部分在线上完成。WhatsApp +60 19-627 3143，或电邮 <!--email_off-->hunter@hunterfoomedia.com<!--/email_off-->。"),
])
HFAQ["ms"] = dict(kicker="Soalan lazim", h="Soalan yang mungkin anda ada", qa=[
 ("Apa yang Hunter Foo Media buat?",
  "Kami membantu perniagaan di Malaysia dan Singapura dengan automasi AI. Kami meredakan keresahan syarikat anda terhadap AI, dan membantu anda mengikuti rentak AI: kami menasihati di mana AI sesuai, apa dibuat dahulu dan bagaimana, dan boleh laksanakan bersama anda jika anda mahu."),
 ("Bagaimana anda bekerjasama dengan sebuah syarikat?",
  "Kami bekerja secara nasihat yang tertanam dalam pasukan anda. Kami mempelajari cara perniagaan dan pasukan anda berfungsi, kemudian cadangkan di mana AI sesuai dan apa yang perlu dibuat dahulu. Pelaksanaan secara langsung adalah pilihan; anda boleh bermula dengan nasihat sahaja. Ada satu mesyuarat perunding sebulan."),
 ('Apa itu jurutera AI yang ditempatkan di tapak (Forward Deployed Engineer, FDE)?',
  'Jurutera AI yang ditempatkan di tapak (Forward Deployed Engineer, FDE) bekerja di dalam syarikat, bukan menjual pakej perisian dari luar. Kami dahulu pelajari bagaimana perniagaan dan pasukan anda benar-benar berfungsi, kemudian nasihat di mana AI sesuai, apa dibuat dahulu dan bagaimana. Itulah cara Hunter Foo Media bekerja dengan perniagaan di Malaysia dan Singapura: anda boleh bermula dengan nasihat sahaja, dan pelaksanaan secara langsung adalah pilihan. <a class="hm-link" href="#stages">Lihat empat peringkat</a> (video bahasa Inggeris).'),
 ("Berapa kosnya?",
  "Bergantung kepada skop. <a class=\"hm-link\" href=\"https://wa.me/60196273143\" target=\"_blank\" rel=\"noopener noreferrer\">Hubungi kami di WhatsApp untuk sebut harga</a>."),
 ("Adakah AI akan hantar mesej kepada pelanggan tanpa kelulusan saya?",
  "Tidak. Templat mesej keluar perlu anda luluskan dahulu. Draf menunggu dalam barisan sehingga seorang manusia meluluskannya."),
 ('Adakah Hunter Foo Media sebuah agensi AI di Kuala Lumpur?',
  'Ya. Hunter Foo Media ialah agensi AI yang berpangkalan di Kuala Lumpur (Salak Selatan) dan bekerja dengan PKS di Malaysia dan Singapura. <a class="hm-link" href="/ai-agency-kuala-lumpur/">Agensi AI di Kuala Lumpur</a>.'),
 ('Adakah anda menyediakan automasi AI untuk PKS di Malaysia?',
  'Ya. Kami membantu PKS Malaysia mengautomasikan kerja berulang seperti pertanyaan WhatsApp, pesanan dan susulan pelanggan, dan staf anda meluluskan apa-apa yang dihantar kepada pelanggan. <a class="hm-link" href="/ai-automation-malaysia/">Automasi AI untuk PKS Malaysia</a>.'),
 ('Bolehkah saya mendapatkan jurutera AI yang ditempatkan di tapak (FDE) di Malaysia?',
  'Boleh. Hunter Foo Media bekerja dengan perniagaan di Malaysia sebagai Forward Deployed Engineer (FDE). Kami memahami cara pasukan anda bekerja, kemudian menasihati di mana AI sesuai dan apa yang perlu dibuat dahulu. Anda boleh bermula dengan nasihat sahaja. <a class="hm-link" href="/notes/what-is-a-forward-deployed-engineer/">Boss tanya saya, patut ke upah jurutera AI?</a>.'),
 RANKING_QA["ms"],
 ("Di mana anda berada, dan bagaimana nak hubungi?",
  "Kami berpangkalan di Kuala Lumpur dan bekerja dengan perniagaan di Malaysia dan Singapura, kebanyakannya secara dalam talian. WhatsApp +60 19-627 3143 atau e-mel <!--email_off-->hunter@hunterfoomedia.com<!--/email_off-->."),
])

import re as _re
def _faq_plain(s):
    # strips tags and the <!--email_off--> markers (they stop Cloudflare Email Obfuscation rewriting the address in the visible answer)
    return html.unescape(_re.sub(r"<!--.*?-->|<[^>]+>", "", s))

def _home_faq(k):
    f = HFAQ[k]
    items = "".join('<details%s><summary>%s</summary><p>%s</p></details>' % (' open' if i == 0 else '', q, a) for i, (q, a) in enumerate(f["qa"]))
    return ('<section class="paper pd-faq-wrap" id="faq" aria-labelledby="hm-faq-h"><div class="wrap section"><div class="pd-faq">'
            '<p class="pd-kicker">%s</p><h2 id="hm-faq-h">%s</h2>%s</div></div></section>\n') % (f["kicker"], f["h"], items)
def _main(k):
    h = H[k]; w = WB[k]
    wa = WA + "?text=" + urllib.parse.quote(h["wamsg"], safe="")
    chk = lambda xs: '<ul class="ad-checks">' + "".join("<li>%s<span>%s</span></li>" % (CHECK, x) for x in xs) + "</ul>"
    tier = lambda tag, t, sub, xs, cls, fee: ('<div class="ad-panel wb-tier%s"><p class="wb-tag">%s</p><h3>%s</h3><p class="wb-sub">%s</p>%s'
                                              '%s</div>') % (cls, tag, t, sub, chk(xs), fee)
    demos = PRODUCTS[k]["services"]
    out = []
    # Hero (v8: no pill row; secondary CTA → #internal)
    out.append(
        '<section class="wrap hm-hero">'
        '<p class="eyebrow"><i></i>%s</p>'
        '<h1>%s</h1>'
        '<p class="hm-pos">%s</p>'
        '<p class="hm-fde">%s</p>'
        '<figure class="hm-3d">'
        '<picture>'
        '<source type="image/webp" srcset="/assets/hfm-ai-company-3d.webp">'
        '<img src="/assets/hfm-ai-company-3d.jpg" width="1280" height="720" alt="%s" decoding="async" fetchpriority="high">'
        '</picture>'
        '</figure>'
        '<div class="hm-ctas">'
        '<a class="button" href="%s" target="_blank" rel="noopener noreferrer">%s <span aria-hidden="true">↗</span></a>'
        '<a class="button ghost" href="#internal">%s <span aria-hidden="true">→</span></a>'
        '</div>'
        '</section>\n' % (
            h["eyebrow"], h["h1"], h["pos"], h["fde"], html.escape(h["img_alt"], quote=True),
            wa, h["cta_wa"], h["cta1"],
        )
    )
    # Dual sides matching 3D desks
    def side_items(pairs):
        return "".join('<li><span class="hm-side-ico" aria-hidden="true">%s</span><div><strong>%s</strong><span>%s</span></div></li>' % (a[:2], a, b) for a, b in pairs)
    out.append(
        '<section class="wrap hm-sides" id="sides">'
        '<div class="hm-sides-grid">'
        '<article class="hm-side" id="external"><h2><span class="hm-side-tag">%s</span> %s</h2><ul class="hm-side-list">%s</ul></article>'
        '<article class="hm-side" id="internal"><h2><span class="hm-side-tag">%s</span> %s</h2><ul class="hm-side-list">%s</ul></article>'
        '</div>'
        '<p class="hm-more"><a href="#website">%s</a></p>'
        '</section>\n' % (
            h["out_tag"], h["out_h"], side_items(h["out"]),
            h["in_tag"], h["in_h"], side_items(h["in_"]),
            h["web_early"],
        )
    )
    # Slim lead-flow
    out.append(
        '<section class="wrap section hm-sec hm-dark hm-flow" id="automation">'
        '<p class="eyebrow"><i></i>%s</p><h2 class="hm-h2">%s</h2><p class="hm-lede-d">%s</p>'
        '<div class="hm-chips">%s</div>'
        '</section>\n' % (
            h["flow_e"], h["flow_h"], h["flow_p"],
            "".join('<span class="hm-chip">%s</span>' % c for c in h["flow_chips"]),
        )
    )
    # Demos (before packages)
    out.append('<section class="wrap section hm-sec hm-dark" id="demos"><p class="eyebrow"><i></i>%s</p><h2 class="hm-h2">%s</h2><p class="hm-lede-d">%s</p>'
               '<ul class="hm-demos">%s</ul></section>\n' % (
               h["aie"], h["aih"], h["aip"],
               "".join('<li><a href="/products/#demo-%d"><span class="hm-n">0%d</span><h3>%s</h3><p>%s</p><span class="hm-go">%s</span></a></li>' % (i + 1, i + 1, n, d, h["aitry"]) for i, (n, d) in enumerate(demos))))
    # Website packages (moved down)
    out.append('<section class="paper ad-section hm-sec" id="website"><div class="wrap section">'
               '<p class="pd-kicker">%s</p><h2 class="hm-h2">%s</h2><div class="hm-lede">%s</div>'
               '<div class="ad-two wb-two">%s%s</div>%s<p class="hm-more"><a href="/website-design/">%s</a></p>'
               '<p class="ad-fine">%s</p>'
               '</div></section>\n' % (
               h["pkg_kicker"], h["pkg_h"], "".join("<p>%s</p>" % x for x in h["s1p"]),
               tier(w["t1tag"], w["t1h"], w["t1sub"], w["t1"], "", fee_btn(w, 1)), tier(w["t2tag"], w["t2h"], w["t2sub"], w["t2"], " wb-plus", fee_btn(w, 2)), founding_note(w),
               h["more"], w["fine"]))
    # Founder + notes one-liners
    out.append(
        '<section class="wrap hm-more-links" id="more">'
        '<a class="hm-link" href="/about/">%s</a>'
        '<a class="hm-link" href="/notes/">%s</a>'
        '</section>\n' % (h["founder_link"], h["notes_link"])
    )
    # FAQ then contact
    out.append(_home_faq(k))
    out.append('<section class="wrap section contact" id="contact"><p class="eyebrow"><i></i>%s</p><div class="contact-row"><h2>%s</h2><div class="contact-actions">'
               '<a class="button whatsapp" data-wa="%s" href="%s" target="_blank" rel="noopener noreferrer">WhatsApp +60196273143 <span aria-hidden="true">↗</span></a>'
               '<!--email_off--><a class="email-link" href="mailto:hunter@hunterfoomedia.com">hunter@hunterfoomedia.com <span aria-hidden="true">↗</span></a><!--/email_off--><p>%s</p></div></div></section>\n' % (
               h["ce"], h["ch"], html.escape(h["wamsg"]), wa, h["cnote"]))
    return "\n" + "".join(out)

def _ld(k):
    h = H[k]; w = WB[k]
    u = D + "/"
    return {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "@id": D + "/#website", "url": u, "name": "Hunter Foo Media", "publisher": {"@id": D + "/#organization"}},
        {"@type": "WebPage", "@id": u + "#webpage", "url": u, "name": h["title"], "description": h["desc"], "about": {"@id": D + "/#organization"}, "isPartOf": {"@id": D + "/#website"}},
        {"@type": "Service", "@id": u + "#website-building", "name": w["ld"][0], "description": w["ld"][1], "serviceType": "Website building", "provider": {"@id": D + "/#organization"},
         "areaServed": [{"@type": "Country", "name": "Malaysia"}, {"@type": "Country", "name": "Singapore"}], "url": D + "/website-design/"},
        {"@type": "Service", "@id": u + "#management", "name": h["in_h"], "description": h["flow_p"], "serviceType": "Back-office AI automation", "provider": {"@id": D + "/#organization"},
         "areaServed": [{"@type": "Country", "name": "Malaysia"}, {"@type": "Country", "name": "Singapore"}], "url": u + "#internal"},
        {"@type": "Person", "@id": D + "/#founder", "name": "Hunter Foo", "jobTitle": "Founder", "image": D + "/assets/hunter-foo-portrait.jpeg",
         "sameAs": ["https://www.linkedin.com/in/hunterfoo3143/"], "worksFor": {"@id": D + "/#organization"}},
        {"@type": "FAQPage", "@id": u + "#faq", "url": u + "#faq", "isPartOf": {"@id": u + "#webpage"},
         "mainEntity": [{"@type": "Question", "name": _faq_plain(q), "acceptedAnswer": {"@type": "Answer", "text": _faq_plain(a)}} for q, a in HFAQ[k]["qa"]]}]}

HOME = {k: {"title": H[k]["title"], "desc": H[k]["desc"], "main": _main(k), "ld": _ld(k)} for k in H}
