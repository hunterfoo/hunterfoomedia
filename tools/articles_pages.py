# Notes section (URL /notes/; formerly "Articles"): index + article pages (EN / ZH / MS), built by build_i18n.py.
# Write each language natively. No ranking promises, no timelines, no invented numbers, no client names.
WA = "https://wa.me/60196273143"

INDEX = {
 "en": {"title": "Notes on AI Automation, Ads and Hiring | Hunter Foo Media",
        "desc": "Practical notes for businesses in Malaysia and Singapore on AI automation, ads, hiring and content. Written from real work, no hype, to help you keep pace with AI.",
        "eyebrow": "NOTES", "h1": "Notes on AI automation, ads and hiring", "lede": "Practical notes on AI automation, ads, hiring and content for businesses in Malaysia and Singapore. Written from what we actually do.",
        "read": "Read the note", "crumb": "Home", "next": "CONTACT", "cta": "Ask us a question", "wa": "Hi Hunter, I read your notes and have a question:"},
 "zh": {"title": "AI 自动化、广告与招聘笔记｜Hunter Foo Media",
        "desc": "写给马来西亚与新加坡企业的实用笔记，内容涵盖 AI 自动化、广告、招聘与内容经营。都从实际工作出发，不吹牛，帮企业跟上 AI 的脚步。",
        "eyebrow": "笔记", "h1": "AI 自动化、广告与招聘笔记", "lede": "写给马来西亚和新加坡企业的实用笔记：AI 自动化、广告、招聘和内容。都是我们实际在做的事。",
        "read": "阅读全文", "crumb": "首页", "next": "联系", "cta": "有问题直接问", "wa": "你好 Hunter，我看了你的笔记，想问："},
 "ms": {"title": "Catatan Automasi AI, Iklan dan Pengambilan | Hunter Foo Media",
        "desc": "Nota praktikal untuk perniagaan di Malaysia dan Singapura tentang automasi AI, iklan, pengambilan pekerja dan kandungan. Ditulis daripada kerja sebenar, supaya anda kekal seiring dengan AI.",
        "eyebrow": "CATATAN", "h1": "Catatan automasi AI, iklan dan pengambilan", "lede": "Nota praktikal tentang automasi AI, iklan, pengambilan pekerja dan kandungan untuk perniagaan di Malaysia dan Singapura. Berdasarkan kerja yang kami buat sendiri.",
        "read": "Baca catatan", "crumb": "Utama", "next": "HUBUNGI", "cta": "Tanya kami", "wa": "Hai Hunter, saya baca catatan anda dan ada soalan:"},
}

META_HELP = "https://www.facebook.com/business/help/1537759006681893"
TAFEP = "https://www.tal.sg/tafep/employment-practices/recruitment/writing-job-advertisements"
PDPC = "https://www.pdpc.gov.sg/organisations/regulations-decisions/regulatory-guidance/advisory-guidelines-on-the-personal-data-protection-act-for-nric-and-other-national-identification-numbers"

def ext(url, text):
    return '<a href="%s" target="_blank" rel="noopener noreferrer">%s</a>' % (url, text)

ART_EN = """
<p>Facebook and Instagram are where a lot of people scroll after work, on the MRT, or during lunch. A hiring ad there can reach people who are not checking job portals that week. It can also burn money fast if you set it up like a product ad. Here is what we tell Singapore SMEs before they spend on Meta hiring ads.</p>

<h2>1. Meta treats job ads as their own category</h2>
<p>Meta counts an ad as an employment ad when it promotes or links to a job opportunity: full-time or part-time roles, internships, job fairs, or company perks shown alongside openings. General career advice does not count.</p>
<p>For employment ads Meta has a Special Ad Category called <strong>Employment</strong>. You must choose it if you are an advertiser based in the US, or if your ads reach people in the US, Canada or a list of European countries. When it applies, targeting is limited:</p>
<ul>
<li>Age is fixed at 18 to 65+, and you cannot pick a gender.</li>
<li>No postcode targeting and no location exclusions. Targeting a city, address or pin widens to a minimum radius (25 km in the US and Canada, 15 km in Europe).</li>
<li>No demographic or behaviour targeting, only a limited set of approved interests, and no lookalike audiences.</li>
</ul>
<p>If you are a Singapore business and your ads only reach Singapore or Malaysia, Meta does not currently force these restrictions on you, but Ads Manager may still ask whether your campaign is an employment ad. Meta changes these rules from time to time, so check its help page, %s, on the day you set up the campaign.</p>

<h2>2. Do not use targeting to filter people out</h2>
<p>Even where the Employment category is not mandatory, avoid narrowing your audience by age or gender to screen candidates. Meta's advertising policies do not allow discriminatory ads, and in Singapore the Tripartite Guidelines on Fair Employment Practices ask employers to select on skills, experience and qualifications.</p>
<p>The same applies to your wording. TAFEP's %s lists phrases to avoid: age ranges such as "below 30 only", "preferably female", race or religion preferences, and nationality preferences, including lines like "Malaysians welcome". Language requirements need a job-related reason.</p>
<p>What works better is a reasonable location (where people can realistically commute from) and an ad that does the filtering for you by being specific about the job.</p>

<h2>3. Write the ad like a job, not a slogan</h2>
<ul>
<li><strong>First line:</strong> job title and area. "Warehouse assistant, Tuas" beats "Join our growing family!"</li>
<li><strong>The facts people decide on:</strong> pay range if you can share it, working days and shift hours, and three or four real requirements.</li>
<li><strong>What happens next:</strong> "Message us on WhatsApp, we reply within the day" tells people exactly what to do.</li>
<li><strong>A real picture:</strong> the actual workplace, the team at work, or a clean text card with the job title. Stock photos of a smiling office team for a warehouse role attract the wrong people.</li>
<li><strong>No overpromising:</strong> "easy money" or "high pay, no experience" invites rejection and people who drop out at the interview stage.</li>
</ul>
<p>Keep the caption short and easy to scan. If many of your applicants read Chinese or Malay, a separate ad in that language usually reads better than one long mixed caption.</p>

<h2>4. Let applicants reach you on WhatsApp</h2>
<p>Most job seekers here would rather send a WhatsApp message than fill in a long form. Meta lets you run ads that open a WhatsApp chat in one tap. Before the ad goes live, prepare:</p>
<ul>
<li>A greeting that asks three or four simple questions: which job, which area they live in, when they can start, and their relevant experience.</li>
<li>Quick replies for the questions you get every day: pay, hours, location, transport.</li>
<li>Labels in WhatsApp Business (new, screened, interview booked, hired, not suitable) so nobody falls through the cracks.</li>
</ul>
<p>Do not ask for full NRIC numbers over chat. Singapore's PDPC has %s that limit when organisations may collect them.</p>

<h2>5. Speed of reply matters more than the ad</h2>
<p>People who reply to a hiring ad on social media are often messaging several employers at the same time. The ad gets you the conversation; your reply decides whether they show up.</p>
<ul>
<li>Name one person who owns the inbox while the ad is running, and give them fixed times in the day to clear it.</li>
<li>Offer two or three interview slots instead of asking "when are you free?"</li>
<li>Send a reminder the day before and on the morning of the interview.</li>
<li>When the role is filled, tell the people still waiting. It keeps your page's name clean for the next round.</li>
</ul>

<h2>6. Measure conversations and interviews, not likes</h2>
<p>A hiring ad with many likes and few messages has not done its job. Track how many people messaged, how many passed your basic questions, how many attended an interview, and how many started work. Start with a modest budget, change one thing at a time (the image, the first line, the location), and only spend more once people are actually turning up.</p>

<h2>Where we can help</h2>
<p>Hunter Foo Media plans and runs Meta ads for small businesses in Singapore and Malaysia, including hiring ads: campaign setup, caption and image, the WhatsApp reply flow, and a simple report on what is happening. You approve every ad before it runs. We cannot promise a number of applicants or hires, and we are not a recruitment agency, so the hiring decisions stay with you. Fees are by written quote.</p>
<p>For a wider view of keeping a business in step with AI, read <a href="/notes/keeping-your-business-in-step-with-ai/">Keeping your business in step with AI</a>.</p>
""" % (ext(META_HELP, "About ads for employment"), ext(TAFEP, "guide to writing fair job advertisements"), ext(PDPC, "advisory guidelines on NRIC numbers"))

ART_ZH = """
<p>很多人下班、搭 MRT、午休的时候都在刷 Facebook 和 Instagram。招聘广告投在这里，能碰到那些这个星期根本没打开求职网站的人。但如果当成卖产品的广告来投，钱也花得很快。下面是我们和新加坡中小企业老板投 Meta 招聘广告前，一定会先讲清楚的几件事。</p>

<h2>1. 在 Meta 眼里，招聘广告是单独一类</h2>
<p>只要广告在推广或链接到工作机会，例如全职、兼职、实习、招聘会，或者在招人的同时介绍公司福利，Meta 就当它是就业类广告。单纯分享职场建议不算。</p>
<p>就业类广告在 Meta 有一个特殊广告类别，叫 <strong>Employment（就业）</strong>。如果你是美国的广告主，或者广告会投到美国、加拿大和部分欧洲国家，就必须选这个类别。一旦适用，定位会被限制：</p>
<ul>
<li>年龄固定 18 到 65 岁以上，不能选性别。</li>
<li>不能按邮区定位，也不能排除地区。选城市、地址或定位点时，范围会被扩大到最小半径（美国和加拿大 25 公里，欧洲 15 公里）。</li>
<li>不能用人口统计和行为定位，兴趣只能从有限的核准名单里选，也不能用类似受众（Lookalike）。</li>
</ul>
<p>如果你是新加坡公司，广告只投新加坡或马来西亚，Meta 目前没有强制这些限制，但广告管理工具仍可能问你这是不是就业类广告。Meta 会不时调整规则，开广告当天请以官方说明 %s 为准。</p>

<h2>2. 别用定位来“筛人”</h2>
<p>就算 Employment 类别不是强制的，也不要靠年龄、性别把受众收窄来挑人。Meta 的广告政策不允许歧视性广告；新加坡的《公平雇佣实践三方指导原则》也要求雇主按技能、经验和资历来选人。</p>
<p>文案也一样。TAFEP 的 %s 列出了要避免的写法：“30 岁以下”这类年龄限制、“女性优先”、种族或宗教偏好，以及国籍偏好，连“欢迎马来西亚人”这种句子也在里面。语言要求则要有和工作相关的理由。</p>
<p>更有效的做法是：地区设在应征者真的通勤得到的范围，然后把工作写清楚，让广告自己帮你过滤。</p>

<h2>3. 广告要写得像一份工作，不像口号</h2>
<ul>
<li><strong>第一行：</strong>职位加地区。“Tuas 仓库助理”比“加入我们大家庭！”有用得多。</li>
<li><strong>别人做决定要看的资料：</strong>能公开就写薪资范围、上班日和班次时间，再加三四个真实要求。</li>
<li><strong>下一步怎么做：</strong>“WhatsApp 我们，当天回复”，一句话讲清楚。</li>
<li><strong>用真实的图：</strong>真实工作环境、团队在做事的样子，或者一张写着职位的简洁文字图。仓库职位配一张办公室笑脸图库照，只会招来不对的人。</li>
<li><strong>不要夸大：</strong>“轻松赚钱”“高薪免经验”这种字眼容易被拒登，也会招来到面试就消失的人。</li>
</ul>
<p>文案短一点，一眼看得完。如果很多应征者看中文或马来文，另开一条该语言的广告，通常比一大段中英混写好读。</p>

<h2>4. 让应征者直接 WhatsApp 你</h2>
<p>这里大部分求职者宁愿发 WhatsApp，也不想填一张长表格。Meta 可以投一点就打开 WhatsApp 对话的广告。上线前先准备好：</p>
<ul>
<li>一段欢迎语，问三四个简单问题：应征哪个职位、住哪一区、什么时候能开工、有没有相关经验。</li>
<li>每天都会被问的快捷回复：薪水、工时、地点、交通。</li>
<li>WhatsApp Business 标签（新询问、已初筛、已约面试、已录用、不合适），谁都不会漏掉。</li>
</ul>
<p>不要在聊天里要对方的完整 NRIC 号码。新加坡 PDPC 有 %s，限制机构什么时候可以收集。</p>

<h2>5. 回复速度比广告本身更重要</h2>
<p>在社媒上回应招聘广告的人，往往同时在问好几家。广告帮你拿到对话，你的回复决定对方会不会出现。</p>
<ul>
<li>广告在跑的期间，指定一个人负责回复，每天固定几个时间清消息。</li>
<li>直接给两三个面试时段，不要问“你什么时候有空？”</li>
<li>面试前一天和当天早上各提醒一次。</li>
<li>职位招满了，跟还在等的人说一声。下一轮招人时，专页的名声还是干净的。</li>
</ul>

<h2>6. 看对话和面试，不看点赞</h2>
<p>一条招聘广告点赞很多、私讯很少，就是没做到它该做的事。要记的是：多少人发了消息、多少人通过基本问题、多少人来面试、多少人真的上班。预算先从小开始，一次只改一样（图片、第一行、地区），等真的有人来面试了再加钱。</p>

<h2>我们能帮什么</h2>
<p>Hunter Foo Media 帮新加坡和马来西亚的企业规划和投放 Meta 广告，包括招聘广告：开设广告活动、写文案做图、设好 WhatsApp 回复流程，再给你一份看得懂的简单报告。每条广告上线前都由你确认。我们不能保证有多少人应征或录用；我们也不是职业中介，录不录用由你决定。费用以书面报价为准。</p>
<p>若想从更宽的角度看企业如何跟上 AI，可阅读<a href="/notes/keeping-your-business-in-step-with-ai/">AI 不停迭代，公司怎样持续跟上？</a>。</p>
""" % (ext(META_HELP, "About ads for employment"), ext(TAFEP, "公平招聘广告写作指南"), ext(PDPC, "关于 NRIC 号码的咨询指南"))

ART_MS = """
<p>Ramai orang membuka Facebook dan Instagram selepas kerja, dalam MRT atau masa rehat makan tengah hari. Iklan kerja di situ boleh sampai kepada orang yang minggu itu langsung tidak membuka portal kerja. Tapi kalau disediakan macam iklan produk, bajet boleh habis dengan cepat. Ini perkara yang kami terangkan kepada PKS di Singapura sebelum mereka berbelanja untuk iklan pengambilan pekerja di Meta.</p>

<h2>1. Meta letak iklan kerja dalam kategori tersendiri</h2>
<p>Meta anggap sesuatu iklan itu iklan pekerjaan apabila ia mempromosikan atau memaut kepada peluang kerja: jawatan sepenuh masa atau separuh masa, latihan industri, pameran kerjaya, atau faedah syarikat yang ditunjukkan bersama jawatan kosong. Nasihat kerjaya secara umum tidak termasuk.</p>
<p>Untuk iklan pekerjaan, Meta ada Kategori Iklan Khas bernama <strong>Employment</strong>. Anda wajib memilihnya jika anda pengiklan yang berpangkalan di Amerika Syarikat, atau iklan anda sampai kepada orang di AS, Kanada atau beberapa negara Eropah. Apabila ia terpakai, sasaran dihadkan:</p>
<ul>
<li>Umur ditetapkan 18 hingga 65+, dan jantina tidak boleh dipilih.</li>
<li>Tiada sasaran poskod dan tiada pengecualian lokasi. Sasaran bandar, alamat atau pin akan diluaskan kepada radius minimum (25 km di AS dan Kanada, 15 km di Eropah).</li>
<li>Tiada sasaran demografi atau tingkah laku, minat terhad kepada senarai yang diluluskan, dan tiada lookalike audience.</li>
</ul>
<p>Jika anda perniagaan Singapura dan iklan hanya sampai ke Singapura atau Malaysia, buat masa ini Meta tidak mewajibkan sekatan tersebut, tetapi Ads Manager mungkin masih bertanya sama ada kempen anda iklan pekerjaan. Peraturan Meta berubah dari semasa ke semasa, jadi semak halaman bantuannya, %s, pada hari anda menyediakan kempen.</p>

<h2>2. Jangan guna sasaran untuk menapis orang</h2>
<p>Walaupun kategori Employment tidak wajib, elakkan menyempitkan khalayak mengikut umur atau jantina untuk memilih calon. Polisi pengiklanan Meta tidak membenarkan iklan yang mendiskriminasi, dan di Singapura, Tripartite Guidelines on Fair Employment Practices meminta majikan memilih berdasarkan kemahiran, pengalaman dan kelayakan.</p>
<p>Begitu juga dengan ayat iklan. %s daripada TAFEP menyenaraikan frasa yang perlu dielakkan: had umur seperti "bawah 30 sahaja", "perempuan diutamakan", keutamaan kaum atau agama, dan keutamaan kewarganegaraan, termasuk ayat seperti "Malaysians welcome". Syarat bahasa pula perlu ada sebab yang berkaitan dengan kerja.</p>
<p>Cara yang lebih berkesan: tetapkan lokasi yang munasabah (kawasan yang calon betul-betul boleh berulang-alik), dan biar iklan itu sendiri yang menapis dengan menerangkan kerja secara jelas.</p>

<h2>3. Tulis iklan macam tawaran kerja, bukan slogan</h2>
<ul>
<li><strong>Baris pertama:</strong> jawatan dan kawasan. "Pembantu gudang, Tuas" lebih berkesan daripada "Sertai keluarga kami!"</li>
<li><strong>Fakta yang orang guna untuk buat keputusan:</strong> julat gaji jika boleh dikongsi, hari bekerja dan waktu syif, serta tiga atau empat syarat sebenar.</li>
<li><strong>Langkah seterusnya:</strong> "WhatsApp kami, kami balas pada hari yang sama" terus beritahu orang apa perlu dibuat.</li>
<li><strong>Gambar sebenar:</strong> tempat kerja sebenar, pasukan yang sedang bekerja, atau kad teks ringkas dengan nama jawatan. Gambar stok pejabat yang tersenyum untuk kerja gudang akan menarik orang yang salah.</li>
<li><strong>Jangan berlebih-lebihan:</strong> "duit mudah" atau "gaji tinggi tanpa pengalaman" mudah ditolak dan menarik orang yang hilang pada peringkat temu duga.</li>
</ul>
<p>Pastikan kapsyen pendek dan mudah dibaca sekali imbas. Jika ramai pemohon membaca bahasa Melayu atau Cina, iklan berasingan dalam bahasa itu biasanya lebih mudah difahami daripada satu kapsyen panjang yang bercampur.</p>

<h2>4. Biar pemohon hubungi anda di WhatsApp</h2>
<p>Kebanyakan pencari kerja di sini lebih suka hantar mesej WhatsApp daripada mengisi borang panjang. Meta membolehkan iklan yang membuka chat WhatsApp dengan satu ketikan. Sebelum iklan disiarkan, sediakan:</p>
<ul>
<li>Mesej sambutan yang bertanya tiga atau empat soalan mudah: jawatan mana, tinggal di kawasan mana, bila boleh mula, dan pengalaman berkaitan.</li>
<li>Quick replies untuk soalan yang ditanya setiap hari: gaji, waktu kerja, lokasi, pengangkutan.</li>
<li>Label dalam WhatsApp Business (baharu, sudah disaring, temu duga ditetapkan, diambil bekerja, tidak sesuai) supaya tiada siapa tercicir.</li>
</ul>
<p>Jangan minta nombor NRIC penuh melalui chat. PDPC Singapura ada %s yang mengehadkan bila organisasi boleh mengumpulnya.</p>

<h2>5. Kelajuan membalas lebih penting daripada iklan</h2>
<p>Orang yang membalas iklan kerja di media sosial selalunya sedang menghubungi beberapa majikan serentak. Iklan memberi anda perbualan; balasan anda yang menentukan sama ada mereka datang.</p>
<ul>
<li>Tetapkan seorang yang bertanggungjawab atas inbox sepanjang iklan berjalan, dengan waktu tetap setiap hari untuk membalas.</li>
<li>Tawarkan dua atau tiga slot temu duga, jangan tanya "bila anda free?"</li>
<li>Hantar peringatan sehari sebelum dan pada pagi temu duga.</li>
<li>Apabila jawatan sudah diisi, beritahu mereka yang masih menunggu. Nama page anda kekal baik untuk pusingan seterusnya.</li>
</ul>

<h2>6. Ukur perbualan dan temu duga, bukan like</h2>
<p>Iklan kerja yang banyak like tetapi sedikit mesej belum buat kerjanya. Jejak berapa orang menghantar mesej, berapa lulus soalan asas, berapa hadir temu duga, dan berapa benar-benar mula bekerja. Mulakan dengan bajet sederhana, ubah satu perkara pada satu masa (gambar, baris pertama, lokasi), dan tambah bajet hanya selepas orang betul-betul datang.</p>

<h2>Di mana kami boleh bantu</h2>
<p>Hunter Foo Media merancang dan menjalankan iklan Meta untuk perniagaan kecil di Singapura dan Malaysia, termasuk iklan pengambilan pekerja: persediaan kempen, kapsyen dan gambar, aliran balasan WhatsApp, dan laporan ringkas tentang apa yang berlaku. Anda luluskan setiap iklan sebelum ia disiarkan. Kami tidak boleh menjanjikan bilangan pemohon atau pekerja, dan kami bukan agensi pekerjaan, jadi keputusan pengambilan kekal di tangan anda. Yuran melalui sebut harga bertulis.</p>
<p>Untuk pandangan yang lebih luas tentang cara perniagaan kekal seiring dengan AI, baca <a href="/notes/keeping-your-business-in-step-with-ai/">Bagaimana perniagaan boleh kekal seiring dengan AI</a>.</p>
""" % (ext(META_HELP, "About ads for employment"), ext(TAFEP, "Panduan menulis iklan kerja yang adil"), ext(PDPC, "garis panduan nasihat tentang nombor NRIC"))

ART2_EN = """
<p>My view is that over the next two to three years, every company will gradually realise the AI era has arrived. That realisation brings anxiety, and anxious businesses tend to grab at whatever help is on offer. The trouble is that while AI keeps changing, there is no way to know which technology or feature will actually work best for you.</p>

<h2>How fast AI moves</h2>
<p>I started working with AI in early 2025. Since then I have watched one feature after another take off and then fade. Something can be the hottest thing around for six months and then drop away just as quickly. That is how fast AI moves.</p>
<p>As of 30 October 2026, it is still changing, and it will keep changing. So what does a new company need to keep in step with it? A subscription? A course? Something else? Honestly, there is no standard answer.</p>

<h2>What we do at HFM</h2>
<p>HFM is an AI agency, and we work as Forward Deployed Engineers (FDEs). A Forward Deployed Engineer works embedded with the client's team, deploying the technology and adapting it to their real business, rather than just selling them a tool. Our job is to help brands and companies stay on the front line of a technology that never stops moving, and keep up with it continuously.</p>

<h2>Two sides of every business</h2>
<p>At its core, any company comes down to two sides: the work that faces outward and the work that runs inside. Put bluntly, one is sales and the other is management.</p>
<p>Making a sale usually depends on one thing: trust. When people can look you up online and find real information about your company, they trust you more. That is why the most basic thing you need is a website.</p>

<h2>Why the website comes first</h2>
<p>People ask me whether Facebook, Instagram or Xiaohongshu is enough. Social media matters, and it is part of the process I describe below. But compare the two: a customer comes across you on social media, or a customer asks ChatGPT or searches on Google and your company comes up. Which one do you think builds more trust? Being findable in search and in AI answers, with a website of your own behind it, is the foundation everything else is built on.</p>

<h2>Next: from public platforms to your own channel</h2>
<p>Once that first layer is in place, you build the sales funnel. Social media gets people interested, and the deal is done on WhatsApp. This is what we call moving customers from the public domain to the private domain: from open platforms into a direct conversation with you.</p>
<p>That is the basic flow, and it is how your company starts bringing AI into the business, step by step.</p>
<p><strong>Have you started bringing AI into your business?</strong></p>

<h2>Where to start</h2>
<p>If you are not sure what your first step should be, take a look at <a href="/website-design/">our website building service</a> and the rest of what we do, or message me on WhatsApp. Hunter Foo Media can build the website, the social media content and the WhatsApp flow with you, and you approve each step. We do not promise search rankings or recommendations from AI tools. Fees are by written quote.</p>
<p>If you are planning hiring ads, see also <a href="/notes/meta-hiring-ads-singapore-sme/">what to know before running Meta hiring ads in Singapore</a>.</p>
<p>For this week's AI updates, see also <a href="/notes/ai-tools-keep-changing-your-bottleneck-does-not/">AI tools keep changing. Your bottleneck doesn't</a>.</p>
"""

ART2_ZH = """
<p>我的看法是：未来 2 到 3 年，每一间公司都会逐渐意识到 AI 时代已经到来。这会带来焦虑，焦虑之下，很多人就开始盲目地寻求帮助。可是在 AI 技能不停迭代的过程中，你根本无法知道哪一个技术或者功能才是最有效的。</p>

<h2>AI 迭代有多快</h2>
<p>我是在 2025 年初开始接触 AI 的。这段时间里，我看着一个又一个 AI 功能崛起，又看着它们没落。一个功能可以非常火爆 6 个月，然后迅速没落，这就是 AI 迭代的速度！</p>
<p>现在是 2026 年 10 月 30 日，AI 科技还会继续迭代。对于一间新的公司，应该具备什么条件，才可以和 AI 科技同步？是订阅吗？是上课吗？还是什么？其实没有标准答案！</p>

<h2>HFM 在做什么</h2>
<p>在 HFM，我们是一家 AI Agency，做的是前沿部署工程师（FDE，Forward Deployed Engineer）。前沿部署工程师会进到客户的团队里一起工作，把技术部署到你真实的业务里，并按实际情况去调整，而不只是卖一个工具给你。我们要做的，是在不断迭代的 AI 科技领域里，帮品牌和公司站在前线，持续跟上。</p>

<h2>公司的两条主线：主外和主内</h2>
<p>整个公司的核心链接，基本上分为两部分：主外和主内。简单粗暴地说，一个是业绩，一个是管理。</p>
<p>交易或者业绩，往往需要一个东西，叫做信任（Trust）。如果别人可以在网上搜到你的信息，信任度会更高。所以最基础需要的，是网站！</p>

<h2>为什么先做网站</h2>
<p>有人问：Facebook、IG 或者小红书可以吗？社交媒体当然有用，下面讲的流程也少不了它。但如果给你做个对比：客户在社交媒体上刷到你，和客户在 ChatGPT 或 Google 搜寻时就看到你的公司，你觉得哪一个带来的信任度比较高？能在搜索和 AI 回答里被找到，背后再有一个属于你自己的网站，这才是一切的基础。</p>

<h2>接下来：从公域到私域</h2>
<p>有了第一层，接下来就开始做销售漏斗（sales funnel）：在社交媒体上种草，然后到 WhatsApp 做交易。这就是所谓的从公域到私域。</p>
<p>这就是基本流程，让你的公司逐步结合 AI 科技！</p>
<p><strong>你开始结合AI了吗？</strong></p>

<h2>从哪里开始</h2>
<p>如果你还不确定第一步该做什么，可以先看看我们的<a href="/website-design/">网站建设服务</a>和其他服务，或者直接 WhatsApp 我。Hunter Foo Media 可以和你一起把网站、社交媒体内容和 WhatsApp 流程做起来，每一步都由你确认。我们不保证搜索排名，也不保证会被 AI 工具推荐。费用以书面报价为准。</p>
<p>如果要在新加坡投放招聘广告，也可以先看<a href="/notes/meta-hiring-ads-singapore-sme/">投 Meta 招聘广告前要知道的事</a>。</p>
<p>若想看本周的 AI 更新，也可以先看<a href="/notes/ai-tools-keep-changing-your-bottleneck-does-not/">工具每个月都在变，你的瓶颈不会</a>。</p>
"""

ART2_MS = """
<p>Pada pandangan saya, dalam dua hingga tiga tahun akan datang, setiap syarikat akan perlahan-lahan sedar bahawa era AI sudah tiba. Kesedaran itu membawa kebimbangan, dan apabila bimbang, ramai yang terus mencari bantuan tanpa arah. Masalahnya, selagi AI terus berubah, anda tidak dapat tahu teknologi atau fungsi mana yang benar-benar paling berkesan.</p>

<h2>Betapa pantasnya AI berubah</h2>
<p>Saya mula menggunakan AI pada awal 2025. Sejak itu, saya melihat satu demi satu fungsi AI naik, kemudian merosot. Sesuatu fungsi boleh jadi sangat popular selama enam bulan, kemudian cepat dilupakan. Itulah kelajuan AI berubah!</p>
<p>Setakat 30 Oktober 2026, teknologi AI masih terus berubah, dan akan terus berubah. Jadi, apa yang syarikat baharu perlukan untuk kekal seiring dengannya? Langganan? Kursus? Atau sesuatu yang lain? Sebenarnya, tiada jawapan standard!</p>

<h2>Apa yang kami buat di HFM</h2>
<p>HFM ialah sebuah agensi AI, dan kami bekerja sebagai Forward Deployed Engineer (FDE). Forward Deployed Engineer ialah jurutera yang bekerja bersama pasukan pelanggan, memasang dan menyesuaikan teknologi dengan perniagaan sebenar mereka, bukan sekadar menjual alat. Tugas kami ialah membantu jenama dan syarikat kekal di barisan hadapan dalam teknologi AI yang tidak henti berubah, dan terus mengikutinya secara berterusan.</p>

<h2>Dua bahagian dalam setiap perniagaan</h2>
<p>Pada dasarnya, sesebuah syarikat boleh dibahagikan kepada dua: urusan luar dan urusan dalam. Secara mudahnya, satu ialah jualan, satu lagi pengurusan.</p>
<p>Jualan biasanya bergantung pada satu perkara: kepercayaan. Apabila orang boleh mencari maklumat syarikat anda dalam talian, kepercayaan mereka lebih tinggi. Sebab itu, perkara paling asas yang anda perlukan ialah laman web!</p>

<h2>Kenapa laman web dahulu</h2>
<p>Ada yang bertanya, cukupkah Facebook, Instagram atau Xiaohongshu sahaja? Media sosial memang penting, dan ia sebahagian daripada aliran yang saya terangkan di bawah. Tapi cuba bandingkan: pelanggan terjumpa anda di media sosial, atau pelanggan bertanya kepada ChatGPT atau mencari di Google dan syarikat anda muncul. Pada pendapat anda, mana satu yang membina lebih banyak kepercayaan? Boleh ditemui dalam carian dan jawapan AI, dengan laman web milik anda sendiri di belakangnya, itulah asas kepada segala-galanya.</p>

<h2>Seterusnya: dari platform awam ke saluran anda sendiri</h2>
<p>Selepas lapisan pertama siap, barulah bina corong jualan (sales funnel): tarik minat orang di media sosial, kemudian tutup jualan di WhatsApp. Inilah yang dipanggil membawa pelanggan dari ruang awam ke ruang peribadi, iaitu dari platform terbuka kepada perbualan terus dengan anda.</p>
<p>Itulah aliran asasnya, supaya syarikat anda boleh menggabungkan teknologi AI langkah demi langkah.</p>
<p><strong>Sudahkah anda mula membawa AI ke dalam perniagaan anda?</strong></p>

<h2>Di mana hendak bermula</h2>
<p>Jika anda belum pasti apa langkah pertama, lihat <a href="/website-design/">servis pembinaan laman web</a> kami dan servis lain, atau WhatsApp saya terus. Hunter Foo Media boleh membina laman web, kandungan media sosial dan aliran WhatsApp bersama anda, dan anda luluskan setiap langkah. Kami tidak menjanjikan kedudukan carian atau cadangan daripada alat AI. Yuran melalui sebut harga bertulis.</p>
<p>Jika anda merancang iklan pengambilan pekerja, lihat juga <a href="/notes/meta-hiring-ads-singapore-sme/">apa yang perlu diketahui sebelum menjalankan iklan kerja Meta di Singapura</a>.</p>
<p>Untuk kemas kini AI minggu ini, lihat juga <a href="/notes/ai-tools-keep-changing-your-bottleneck-does-not/">Alat AI berubah setiap bulan, kekangan anda tidak</a>.</p>
"""

ART3_EN = """
<p>This week (10–16 November 2026) brought a few more AI updates. After going through them, what I want to tell businesses in Malaysia and Singapore is not which tool to adopt first. Tools change every month. Your bottleneck does not.</p>

<h2>Businesses in ChatGPT: an AI can only repeat what it can read</h2>
<p>OpenAI has released a beta called Businesses in ChatGPT. Businesses can claim their profile; those that qualify can also build an agent to answer customer questions. It is not confirmed to be open in Malaysia and Singapore.</p>
<p>Even if it opens later, the core point does not change: an AI only repeats the information it can read. If your service pages, FAQs, and Google Business Profile — address, hours, and what you do — are unclear, a smarter ChatGPT still cannot invent an accurate answer. Getting the website and Google Business Profile right matters more than waiting for a feature to arrive here.</p>

<h2>Sierra Poppy 1.0: it does not matter whether the buyer is a person or an AI</h2>
<p>Sierra has released Poppy 1.0, which lets an AI assistant act for the user when dealing with a business. Shopify and Wix have it on by default.</p>
<p>If you sell products or provide a service, the visitor may soon be a customer's AI assistant, not only a person. But a buyer who is a person and a buyer who is an AI still need the same things: what you offer, what it costs, and whether it is in stock. If that is clear on the page, they can decide. You do not have to chase a new protocol first. Put those basics where they can be found.</p>

<h2>a16z's agent economy: the job of a website is to help you get chosen</h2>
<p>a16z says AI agents already make up most of the web's traffic, and puts forward the idea of an agent economy. I do not have my own figures on whether agents are already in the majority; I am passing on their claim.</p>
<p>What businesses should take seriously is the next layer: more of the comparing, shortlisting, and ordering will be done by machines. The job of a website is no longer only to be read by people. It is to help you get chosen. Write your FAQ and service pages so a machine can understand them too: what you do, what you do not do, how to reach you, and what the next step is. If that is clear, a machine can recommend you. If it is vague, you are easier to skip.</p>

<h2>Baidu KOOKO: writing software is getting cheaper; knowing what to build is not</h2>
<p>According to a third-party account, Baidu's KOOKO has been shown generating a website, a booking system, and an admin backend through chat. It is not confirmed to be available outside China.</p>
<p>Even if it becomes available later, this does not change: writing software is getting cheaper; knowing what should be built has not. A tool can quickly put up a booking page or a backend. Who your customers are, which process to fix first, who follows up after it goes live, and what you do when something goes wrong — those still need a person to think through. Get the business clear, then choose the tool.</p>

<h2>Tools change. The bottleneck does not.</h2>
<p>Look at these four updates together, and the same sentence appears: tools change every month; your bottleneck does not. The bottleneck is usually still this: people cannot find you, cannot understand you, or do not know how to reach you next.</p>
<p>At Hunter Foo Media, we start with your business, then advise where AI fits and what to do first. Implementation is optional. What we set out to do is: 解决企业对 AI 的焦虑，帮你跟上 AI 的脚步.</p>

<h2>Where to start</h2>
<p>If you are not sure what your first step should be, take a look at <a href="/website-design/">our website building service</a> and <a href="/services/">what we offer</a>, or message me on WhatsApp. Making your website, FAQ and Google Business Profile clear is already preparation for these new tools. You approve each step. We do not promise search rankings or recommendations from AI tools. Fees are by written quote.</p>
<p>For a wider view of keeping a business in step with AI, read <a href="/notes/keeping-your-business-in-step-with-ai/">Keeping your business in step with AI</a>.</p>
"""

ART3_ZH = """
<p>本周（2026 年 11 月 10 日至 16 日）又有几项 AI 更新。我一个一个看下来，真正想跟新马企业说的，不是该立刻去用哪一个工具，而是：工具每个月都在变，你的瓶颈不会。</p>

<h2>ChatGPT 里的商家资料：AI 只能复述它读得到的东西</h2>
<p>OpenAI 推出了「Businesses in ChatGPT」测试版。商家可认领自己的资料；符合资格的，还可以建一个 agent，用来回答顾客的问题。新马目前还未确认开放。</p>
<p>就算以后开放了，这件事的核心也没有变：AI 只会复述它读得到的资料。网站上的服务说明、常见问题，以及 Google Business Profile 里的地址、营业时间和业务介绍，如果写得不清楚，ChatGPT 再聪明也变不出准确的答案。所以先把网站和 Google Business Profile 写对，比等一个功能在新马上线更要紧。</p>

<h2>Sierra Poppy 1.0：来买的不管是人还是 AI</h2>
<p>Sierra 发布了 Poppy 1.0，让 AI 助理代用户跟商家办事。Shopify、Wix 已默认开放。</p>
<p>对卖东西或提供服务的企业来说，以后上门的不一定是人，也可能是顾客的 AI 助理。但买家是人还是 AI 都一样，只要知道是什么、多少钱、有没有货。页面写清楚，对方才下得了决定。不必先去追一个新协议；先把这些基本信息放在对方找得到的地方。</p>

<h2>a16z 说的 agent economy：网站的工作是让你被选中</h2>
<p>a16z 称，AI agent 已占网络流量的多数，并提出 agent economy。流量是不是已经过半，我没有自己的数据，这里只转述他们的判断。</p>
<p>值得企业认真想的，是后面那一层：以后帮顾客比较、筛选、下单的，会越来越多是机器。网站的工作不再只是给人看，而是让你被选中。FAQ 和服务页要写到机器也看得懂：你做什么、不做什么、怎么联系、下一步是什么。写清楚，机器才推荐得出去；写得含糊，就容易被跳过。</p>

<h2>百度 KOOKO：会写软件，不等于知道该写什么</h2>
<p>第三方转述，百度 KOOKO 演示了用聊天生成网站、预约系统和后台。中国以外是否可用，目前还未确认。</p>
<p>就算以后能用，也改变不了这件事：写软件越来越便宜，知道该做什么却没有变便宜。工具可以很快搭出一个预约页或后台，但你的客户是谁、该先解决哪一个流程、上线后谁来跟、出了错怎么收——这些还是要人想清楚。先搞清楚业务，再决定用什么工具。</p>

<h2>工具在变，瓶颈不在变</h2>
<p>把这四件事放在一起看，会发现同一句话：工具每个月都在变，你的瓶颈不会。瓶颈通常还是：别人找不到你、看不懂你、不知道下一步怎么找你。</p>
<p>我们在 Hunter Foo Media 做的，就是先看你的业务，再建议哪里适合用 AI、先做什么；落地执行是可选的。我们要做的是：解决企业对 AI 的焦虑，帮你跟上 AI 的脚步。</p>

<h2>从哪里开始</h2>
<p>如果你还不确定第一步该做什么，可以先看看我们的<a href="/website-design/">网站建设服务</a>和<a href="/services/">服务介绍</a>，或者直接 WhatsApp 我。把网站、FAQ 和 Google Business Profile 写清楚，本身就是在为这些新工具做准备。每一步都由你确认。我们不保证搜索排名，也不保证会被 AI 工具推荐。费用以书面报价为准。</p>
<p>若想从更宽的角度看企业如何跟上 AI，可阅读<a href="/notes/keeping-your-business-in-step-with-ai/">AI 不停迭代，公司怎样持续跟上？</a>。</p>
"""

ART3_MS = """
<p>Minggu ini (10–16 November 2026) muncul lagi beberapa kemas kini AI. Selepas membacanya satu per satu, apa yang ingin saya beritahu perniagaan di Malaysia dan Singapura bukan alat mana yang perlu digunakan segera. Alat berubah setiap bulan. Kekangan anda tidak.</p>

<h2>Businesses in ChatGPT: AI hanya boleh ulangi apa yang ia dapat baca</h2>
<p>OpenAI telah mengeluarkan versi beta bernama Businesses in ChatGPT. Perniagaan boleh menuntut profil mereka; yang layak juga boleh membina agent untuk menjawab soalan pelanggan. Belum disahkan ia dibuka di Malaysia dan Singapura.</p>
<p>Walaupun ia dibuka nanti, terasnya tidak berubah: AI hanya mengulangi maklumat yang dapat dibacanya. Jika halaman perkhidmatan, FAQ, dan Google Business Profile — alamat, waktu operasi, dan apa yang anda lakukan — tidak jelas, ChatGPT yang lebih pintar pun tidak boleh mencipta jawapan yang tepat. Meluruskan laman web dan Google Business Profile lebih penting daripada menunggu ciri itu tiba di sini.</p>

<h2>Sierra Poppy 1.0: pembeli sama ada manusia atau AI, keperluannya sama</h2>
<p>Sierra telah mengeluarkan Poppy 1.0, yang membolehkan pembantu AI mengurus urusan dengan peniaga bagi pihak pengguna. Shopify dan Wix telah membukanya secara lalai.</p>
<p>Jika anda menjual barangan atau menawarkan perkhidmatan, tetamu yang datang mungkin tidak lagi seorang manusia sahaja, tetapi pembantu AI pelanggan. Namun pembeli sama ada manusia atau AI tetap memerlukan perkara yang sama: apa yang anda tawarkan, berapa harganya, dan ada stok atau tidak. Jika itu jelas di halaman, mereka boleh membuat keputusan. Anda tidak perlu mengejar protokol baharu dahulu. Letakkan maklumat asas itu di tempat yang dapat ditemui.</p>

<h2>Agent economy menurut a16z: kerja laman web ialah supaya anda dipilih</h2>
<p>a16z menyatakan agent AI sudah merangkumi sebahagian besar trafik web, dan mengemukakan idea agent economy. Saya tidak mempunyai data sendiri sama ada agent sudah menjadi majoriti; di sini saya hanya menyampaikan dakwaan mereka.</p>
<p>Apa yang patut ditimbang oleh perniagaan ialah lapisan seterusnya: semakin banyak perbandingan, penapisan dan pesanan akan dibuat oleh mesin. Kerja laman web bukan lagi sekadar untuk dibaca orang. Ia ialah supaya anda dipilih. Tulis FAQ dan halaman perkhidmatan supaya mesin juga faham: apa yang anda buat, apa yang anda tidak buat, cara menghubungi anda, dan apa langkah seterusnya. Jika itu jelas, mesin boleh mengesyorkan anda. Jika kabur, anda lebih mudah dilangkau.</p>

<h2>Baidu KOOKO: menulis perisian semakin murah; tahu apa yang patut dibina tidak</h2>
<p>Menurut sumber pihak ketiga, Baidu KOOKO telah didemonstrasikan menjana laman web, sistem tempahan dan backend melalui perbualan. Belum disahkan ia tersedia di luar China.</p>
<p>Walaupun ia tersedia nanti, perkara ini tidak berubah: menulis perisian semakin murah; mengetahui apa yang patut dibina belum menjadi lebih murah. Alat boleh dengan cepat menghasilkan halaman tempahan atau backend. Siapa pelanggan anda, proses mana yang patut diselesaikan dahulu, siapa yang akan susul selepas ia dilancarkan, dan apa yang anda buat apabila sesuatu tersilap — itu masih perlu dipikirkan oleh orang. Jelaskan perniagaan dahulu, kemudian pilih alatnya.</p>

<h2>Alat berubah. Kekangan tidak.</h2>
<p>Lihat keempat-empat kemas kini ini bersama-sama, dan ayat yang sama muncul: alat berubah setiap bulan; kekangan anda tidak. Kekangan biasanya masih ini: orang tidak dapat menemui anda, tidak faham anda, atau tidak tahu bagaimana hendak menghubungi anda seterusnya.</p>
<p>Di Hunter Foo Media, kami bermula dengan perniagaan anda, kemudian menasihati di mana AI sesuai dan apa yang perlu dibuat dahulu. Pelaksanaan adalah pilihan. Apa yang kami ingin buat ialah: 解决企业对 AI 的焦虑，帮你跟上 AI 的脚步.</p>

<h2>Di mana hendak bermula</h2>
<p>Jika anda belum pasti apa langkah pertama, lihat <a href="/website-design/">servis pembinaan laman web</a> kami dan <a href="/services/">apa yang kami tawarkan</a>, atau WhatsApp saya terus. Menjadikan laman web, FAQ dan Google Business Profile anda jelas sudah pun persediaan untuk alat-alat baharu ini. Anda luluskan setiap langkah. Kami tidak menjanjikan kedudukan carian atau cadangan daripada alat AI. Yuran melalui sebut harga bertulis.</p>
<p>Untuk pandangan yang lebih luas tentang cara perniagaan kekal seiring dengan AI, baca <a href="/notes/keeping-your-business-in-step-with-ai/">Bagaimana perniagaan boleh kekal seiring dengan AI</a>.</p>
"""

ART3 = {"slug": "ai-tools-keep-changing-your-bottleneck-does-not", "date": "2026-11-16",
  "en": {"title": "AI Tools Keep Changing. Your Bottleneck Doesn't. | Hunter Foo Media",
         "h1": "AI tools keep changing. Your bottleneck doesn't.",
         "desc": "This week's AI updates — Businesses in ChatGPT, Sierra Poppy, a16z's agent economy, and a Baidu KOOKO demo — point to the same work: make your website and Google Business Profile clear enough to be chosen.",
         "lede": "A few more AI updates landed this week. What I want to tell businesses in Malaysia and Singapore is not which tool to pick up first. Tools change every month. Your bottleneck does not.",
         "eyebrow": "AI · THIS WEEK", "body": ART3_EN, "next": "NEXT STEP", "cta": "Not sure where to start?",
         "wa": "Hi Hunter, I read your note on this week's AI updates. Our business is: ____", "cta_note": "Malaysian number +60196273143. English or Chinese. Fees by written quote."},
  "zh": {"title": "工具每个月都在变，你的瓶颈不会｜Hunter Foo Media",
         "h1": "工具每个月都在变，你的瓶颈不会",
         "desc": "本周 AI 更新：ChatGPT 商家资料、Sierra Poppy、a16z 的 agent economy，以及百度 KOOKO 演示。工具在变，企业该先做的没变：把网站和 Google Business Profile 写清楚。",
         "lede": "本周又有几项 AI 更新。我想跟新马企业说的，不是该立刻去用哪一个工具，而是：工具每个月都在变，你的瓶颈不会。",
         "eyebrow": "AI · 本周观察", "body": ART3_ZH, "next": "下一步", "cta": "不知道从哪里开始？",
         "wa": "你好 Hunter，我看了你写的本周 AI 观察。我们的业务是：＿＿", "cta_note": "马来西亚号码 +60196273143。简体中文或英文都行。费用以书面报价为准。"},
  "ms": {"title": "Alat AI Berubah Setiap Bulan, Kekangan Anda Tidak | Hunter Foo Media",
         "h1": "Alat AI berubah setiap bulan, kekangan anda tidak",
         "desc": "Kemas kini AI minggu ini — Businesses in ChatGPT, Sierra Poppy, agent economy menurut a16z, dan demo Baidu KOOKO — membawa kerja yang sama: pastikan laman web dan Google Business Profile cukup jelas untuk dipilih.",
         "lede": "Beberapa kemas kini AI muncul lagi minggu ini. Apa yang ingin saya beritahu perniagaan di Malaysia dan Singapura bukan alat mana yang perlu digunakan segera. Alat berubah setiap bulan. Kekangan anda tidak.",
         "eyebrow": "AI · MINGGU INI", "body": ART3_MS, "next": "LANGKAH SETERUSNYA", "cta": "Tidak pasti di mana hendak bermula?",
         "wa": "Hai Hunter, saya baca catatan anda tentang kemas kini AI minggu ini. Perniagaan kami: ____", "cta_note": "Nombor Malaysia +60196273143. Bahasa Inggeris atau Cina. Yuran melalui sebut harga bertulis."}}

ART2 = {"slug": "keeping-your-business-in-step-with-ai", "date": "2026-10-30",
  "en": {"title": "Keeping Your Business in Step with AI | Hunter Foo Media",
         "h1": "Keeping your business in step with AI",
         "desc": "AI tools rise and fade fast, and there is no standard way to keep up. Hunter Foo on what a Forward Deployed Engineer does, why trust starts with a website, and the funnel from social media to WhatsApp.",
         "lede": "Sooner or later every company feels the pressure of AI. Here is how I think a business can keep up: build trust first, starting with a website, then a funnel from social media to WhatsApp.",
         "eyebrow": "AI · BUSINESS", "body": ART2_EN, "next": "NEXT STEP", "cta": "Not sure where to start?",
         "wa": "Hi Hunter, I read your article on keeping up with AI. Our business is: ____", "cta_note": "Malaysian number +60196273143. English or Chinese. Fees by written quote."},
  "zh": {"title": "公司怎样和 AI 科技同步？先从信任和网站开始｜Hunter Foo Media",
         "h1": "AI 不停迭代，公司怎样持续跟上？",
         "desc": "AI 功能起落很快，跟上 AI 没有标准答案。Hunter Foo 谈前沿部署工程师（FDE）在做什么、为什么信任从网站开始，以及从社交媒体到 WhatsApp 的销售漏斗。",
         "lede": "每间公司迟早都会感受到 AI 带来的压力。我的看法是：先建立信任，从网站开始，再做从社交媒体到 WhatsApp 的销售漏斗。",
         "eyebrow": "AI · 企业", "body": ART2_ZH, "next": "下一步", "cta": "不知道从哪里开始？",
         "wa": "你好 Hunter，我看了你写的 AI 文章。我们的业务是：＿＿", "cta_note": "马来西亚号码 +60196273143。简体中文或英文都行。费用以书面报价为准。"},
  "ms": {"title": "Kekal Seiring dengan AI: Panduan untuk Perniagaan | Hunter Foo Media",
         "h1": "Bagaimana perniagaan boleh kekal seiring dengan AI",
         "desc": "Alat AI cepat naik dan cepat hilang, dan tiada cara standard untuk kekal seiring. Hunter Foo tentang kerja Forward Deployed Engineer, kenapa kepercayaan bermula dengan laman web, dan corong jualan dari media sosial ke WhatsApp.",
         "lede": "Lambat-laun setiap syarikat akan merasai tekanan AI. Begini saya lihat cara perniagaan boleh kekal seiring: bina kepercayaan dahulu, bermula dengan laman web, kemudian corong jualan dari media sosial ke WhatsApp.",
         "eyebrow": "AI · PERNIAGAAN", "body": ART2_MS, "next": "LANGKAH SETERUSNYA", "cta": "Tidak pasti di mana hendak bermula?",
         "wa": "Hai Hunter, saya baca artikel anda tentang AI. Perniagaan kami: ____", "cta_note": "Nombor Malaysia +60196273143. Bahasa Inggeris atau Cina. Yuran melalui sebut harga bertulis."}}


BUDGET_SPEECH = "https://belanjawan.mof.gov.my/pdf/belanjawan2027/ucapan/bs27.pdf"
TOUCH_EN = "https://belanjawan.mof.gov.my/pdf/belanjawan2027/ucapan/touchpoint-budget-en.pdf"
TOUCH_BM = "https://belanjawan.mof.gov.my/pdf/belanjawan2027/ucapan/touchpoint-budget-bm.pdf"

ART4_EN = """
<p>On 9 October 2026 the government tabled Budget 2027. For this Budget 2027 Malaysia SME AI grant, the %s set aside 30 million ringgit through MDEC to help 4,000 micro, small and medium enterprises (MSMEs) adopt AI and automate their operations. The same programme will also train and certify 5,000 AI professionals. In the official %s, this is named the MDEC AI Enablement Programme (Program Pendayaan AI).</p>
<p>The speech does not say how much each business can get, which costs qualify, who is eligible, or when applications open. The RM30 million also covers training and certification, so it is not a fixed grant for every firm. Applications are not open yet.</p>
<p>You do not have to wait in a vacuum. Start now by sorting out which work in the business is worth automating first. When MDEC publishes the rules, you will have a concrete case ready. If the grant does not come through, that plan still works. These Malaysian grants do not apply to businesses in Singapore. We serve businesses in Malaysia and Singapore; only eligible Malaysian MSMEs could use this programme once it opens.</p>

<h2>What official documents have confirmed</h2>
<p>These points are in the Ministry of Finance documents, not in vendor commentary:</p>
<ul>
<li>A MDEC fund of 30 million ringgit will help 4,000 MSMEs adopt AI and automate their operations, and will train and certify 5,000 AI professionals (Budget Speech 2027, paragraph 157).</li>
<li>The official name in the Budget 2027 touchpoints is the AI Enablement Programme, or Program Pendayaan AI in Malay.</li>
<li>The same touchpoints also list a MADANI MSME &amp; Hawker Digital Grant (Geran Digital PMKS &amp; Penjaja Madani) of 100 million ringgit under Bank Simpanan Nasional (BSN), for MSMEs, cooperatives, professional service providers and hawkers. The amount per applicant, what it covers, and how to apply have not been published. Do not assume the 2025 digital-grant rules still apply.</li>
</ul>
<p>Read the primary sources yourself: the %s and the %s (the Malay text is in the %s).</p>

<h2>What has not been announced yet</h2>
<ul>
<li>The amount of support per business.</li>
<li>Whether help will be a cash grant, a voucher, a payment to a vendor, or something else.</li>
<li>Which costs qualify: subscriptions, training, consulting, or hands-on implementation.</li>
<li>Who may apply, and whether a vendor must be on an approved list.</li>
<li>The application date, form and process.</li>
</ul>
<p>Until MDEC and the Ministry of Finance publish those rules, nobody can honestly promise that a project will be covered, or that an application will be approved.</p>

<h2>What to do now</h2>
<p>While the details are pending, a business can already:</p>
<ul>
<li>Write down one or two tasks that actually take up time, and why they are worth automating first.</li>
<li>Note who does that work today, which tools you already use, and what “done” would look like.</li>
<li>Keep your company or business registration documents ready, so you are not starting from zero when the window opens.</li>
</ul>
<p>Treat any later grant as a possible extra, not as the reason to start. If you want company-side tax treatment of software or related spending, including accelerated capital allowances, ask your tax adviser. We do not give tax advice, and we cannot say whether a particular invoice will qualify.</p>

<h2>How this relates to our FDE service</h2>
<p>If you are not sure which work to automate first, look at our <a href="/services/#ai-consultant">AI consulting / Forward Deployed Engineer (FDE) service</a>, or the rest of <a href="/services/">what we offer</a>. We work inside the business: we learn how the team actually operates, then help you decide where AI fits, what to do first, and how — and we can help implement it if you want us to.</p>
<p>That is not a grant application service, and it does not guarantee that FDE work will be a qualifying cost. Hunter Foo Media is not an MDEC-approved vendor, and we do not appear on any published Budget 2027 vendor list — because no such 2027 list has been published. For a wider view of how we work as Forward Deployed Engineers, see <a href="/notes/keeping-your-business-in-step-with-ai/">Keeping your business in step with AI</a>.</p>
<p>If you would like to sort out a first step, message us on WhatsApp. You approve each step. We do not promise search rankings, grant approval, or recommendations from AI tools. Fees are by written quote.</p>
""" % (ext(BUDGET_SPEECH, "Budget Speech 2027"), ext(TOUCH_EN, "Budget 2027 touchpoints"), ext(BUDGET_SPEECH, "Budget Speech 2027 (PDF)"), ext(TOUCH_EN, "English touchpoints (PDF)"), ext(TOUCH_BM, "Malay ringkasan langkah (PDF)"))

ART4_ZH = """
<p>2026 年 10 月 9 日，政府提呈了 2027 财政预算案 中小企业 AI 补助的相关措施。%s写明：通过 MDEC 拨款 3,000 万令吉，协助 4,000 家微型、小型和中型企业采用 AI 并自动化营运；同一计划也将培训并认证 5,000 名 AI 专业人员。在官方%s里，这项计划的名称是 Program Pendayaan AI（英文为 AI Enablement Programme，下文称 AI 推行计划）。</p>
<p>演词没有写每家的金额、哪些开支算数、谁可以申请，也没有写何时开放。这 3,000 万令吉还包含培训和认证，所以不是每一家都会拿到一笔固定补助。现在还不能申请。</p>
<p>企业不必空等。先理清公司里哪一项工作适合先自动化，等 MDEC 公布细则，再准备申请。就算最后没有补助，这套做法本身仍然用得上。马来西亚这项补助不适用于新加坡的企业。我们服务新马企业；开放后，只有符合资格的马来西亚企业才可能用到它。</p>

<h2>官方已经写明的</h2>
<p>下面这些来自财政部文件，不是厂商自己的解读：</p>
<ul>
<li>MDEC 基金 3,000 万令吉，协助 4,000 家 PMKS 采用 AI 并自动化营运，并培训认证 5,000 名 AI 专业人员（2027 年预算案演词第 157 段）。</li>
<li>预算步骤摘要里的正式名称是 Program Pendayaan AI / AI Enablement Programme（AI 推行计划）。</li>
<li>同一份摘要还列出一项由 BSN 经手的 Geran Digital PMKS &amp; Penjaja Madani（MADANI MSME &amp; Hawker Digital Grant），总额 1 亿令吉，对象包括 PMKS、合作社、专业服务提供者和小贩。每家金额、覆盖范围和申请办法尚未公布。不要假定 2025 年数码补助的旧规则仍然适用。</li>
</ul>
<p>建议直接看原文：%s，以及%s（马来文见%s）。</p>

<h2>尚未公布的</h2>
<ul>
<li>每家能获得多少支持。</li>
<li>援助会是现金、抵用券、付给供应商，还是别的形式。</li>
<li>哪些开支算数：订阅、培训、顾问，还是落地实施。</li>
<li>谁可以申请，以及供应商是否必须先进入认可名单。</li>
<li>申请日期、表格和流程。</li>
</ul>
<p>在 MDEC 和财政部公布这些规则之前，没有人可以诚实保证某个项目一定会被覆盖，或申请一定能获批。</p>

<h2>企业现在可以做的</h2>
<p>细则还没出来，企业已经可以先做这些：</p>
<ul>
<li>写下公司里真正占时间的一两项工作，以及为什么值得先自动化。</li>
<li>记下现在是谁在做、已经在用哪些工具、做到什么程度算完成。</li>
<li>把公司或商业登记文件备齐，等窗口一开，就不用从头找资料。</li>
</ul>
<p>以后如果有补助，把它当成可能的额外支持，而不是动手的前提。如果公司想了解软件或相关开支的税务处理，包括加速资本津贴，请向你的税务顾问查询。我们不提供税务意见，也不能判断某一张发票能不能申报。</p>

<h2>这和我们的 FDE 服务怎么接</h2>
<p>如果还不确定哪一项工作该先自动化，可以先看我们的<a href="/services/#ai-consultant">AI 顾问｜FDE 驻场式陪跑</a>，或<a href="/services/">全部五项服务</a>。我们会进到企业里面，先了解团队怎么做事，再一起判断哪里适合用 AI、先做什么、怎么做；需要落地时，也可以帮忙执行。</p>
<p>这不是代为申请补助的服务，也不能保证 FDE 的工作一定属于合格开支。Hunter Foo Media 不是 MDEC 认可供应商，也不在任何已公布的 2027 年补助供应商名单上——因为这样的 2027 年名单尚未公布。若想更完整地了解我们作为 Forward Deployed Engineer 的做法，可阅读<a href="/notes/keeping-your-business-in-step-with-ai/">AI 不停迭代，公司怎样持续跟上？</a>。</p>
<p>我们做 FDE 驻场式陪跑，为的是解决企业对 AI 的焦虑，帮你跟上 AI 的脚步。若想先理清第一步，欢迎 WhatsApp 我们。每一步都由你确认。我们不保证搜索排名、补助获批，或被 AI 工具推荐。费用以书面报价为准。</p>
""" % (ext(BUDGET_SPEECH, "预算案演词"), ext(TOUCH_BM, "Belanjawan 2027 步骤摘要"), ext(BUDGET_SPEECH, "2027 年预算案演词（PDF）"), ext(TOUCH_EN, "英文步骤摘要（PDF）"), ext(TOUCH_BM, "马来文步骤摘要（PDF）"))

ART4_MS = """
<p>Pada 9 Oktober 2026 kerajaan membentangkan Belanjawan 2027. Untuk Belanjawan 2027 geran AI PMKS ini, %s memperuntukkan 30 juta ringgit melalui MDEC untuk membantu 4,000 perusahaan mikro, kecil dan sederhana (PMKS) menerima pakai AI dan mengautomasikan operasi. Program yang sama juga akan melatih dan memperakui 5,000 profesional AI. Dalam %s rasmi, rancangan ini dinamakan Program Pendayaan AI (AI Enablement Programme).</p>
<p>Ucapan itu tidak menyatakan berapa yang boleh diterima setiap perniagaan, perbelanjaan mana yang layak, siapa yang boleh memohon, atau bila permohonan dibuka. RM30 juta itu juga merangkumi latihan dan pentauliahan, jadi ia bukan geran tetap untuk setiap firma. Permohonan belum dibuka.</p>
<p>Anda tidak perlu menunggu tanpa membuat apa-apa. Mulakan sekarang dengan menyusun kerja mana dalam perniagaan yang wajar diautomasikan dahulu. Apabila MDEC menerbitkan peraturan, anda sudah ada kes yang jelas. Jika geran tidak diluluskan, rancangan itu tetap berguna. Geran Malaysia ini tidak terpakai kepada perniagaan di Singapura. Kami berkhidmat untuk perniagaan di Malaysia dan Singapura; hanya PMKS Malaysia yang layak mungkin menggunakan program ini apabila ia dibuka.</p>

<h2>Apa yang sudah disahkan dokumen rasmi</h2>
<p>Perkara ini ada dalam dokumen Kementerian Kewangan, bukan tafsiran vendor:</p>
<ul>
<li>Dana MDEC sebanyak 30 juta ringgit akan membantu 4,000 PMKS menerima pakai AI dan mengautomasikan operasi, serta melatih dan memperakui 5,000 profesional AI (Ucapan Belanjawan 2027, perenggan 157).</li>
<li>Nama rasmi dalam ringkasan langkah Belanjawan 2027 ialah Program Pendayaan AI, atau AI Enablement Programme dalam bahasa Inggeris.</li>
<li>Ringkasan yang sama juga menyenaraikan Geran Digital PMKS &amp; Penjaja Madani (MADANI MSME &amp; Hawker Digital Grant) berjumlah 100 juta ringgit di bawah Bank Simpanan Nasional (BSN), untuk PMKS, koperasi, penyedia perkhidmatan profesional dan penjaja. Amaun setiap pemohon, skop, dan cara memohon belum diterbitkan. Jangan anggap peraturan geran digital 2025 masih terpakai.</li>
</ul>
<p>Baca sumber utama sendiri: %s dan %s (teks bahasa Inggeris ada dalam %s).</p>

<h2>Apa yang belum diumumkan</h2>
<ul>
<li>Amaun bantuan untuk setiap perniagaan.</li>
<li>Sama ada bantuan akan berbentuk geran tunai, baucar, bayaran kepada vendor, atau lain-lain.</li>
<li>Perbelanjaan mana yang layak: langganan, latihan, perundingan, atau pelaksanaan di tapak.</li>
<li>Siapa yang boleh memohon, dan sama ada vendor mesti berada dalam senarai diluluskan.</li>
<li>Tarikh, borang dan proses permohonan.</li>
</ul>
<p>Sehingga MDEC dan Kementerian Kewangan menerbitkan peraturan itu, tiada siapa yang boleh berjanji secara jujur bahawa sesuatu projek akan dilindungi, atau bahawa permohonan akan diluluskan.</p>

<h2>Apa yang boleh dilakukan sekarang</h2>
<p>Sementara butiran belum keluar, perniagaan sudah boleh:</p>
<ul>
<li>Tulis satu atau dua tugas yang benar-benar mengambil masa, dan mengapa ia wajar diautomasikan dahulu.</li>
<li>Catat siapa yang membuat kerja itu hari ini, alat yang sudah digunakan, dan apa maksud “siap”.</li>
<li>Sediakan dokumen pendaftaran syarikat atau perniagaan, supaya anda tidak bermula dari kosong apabila tetingkap dibuka.</li>
</ul>
<p>Anggap sebarang geran kemudian sebagai tambahan yang mungkin, bukan sebab untuk bermula. Jika syarikat ingin tahu tentang rawatan cukai untuk perisian atau perbelanjaan berkaitan, termasuk elaun modal dipercepatkan, tanya penasihat cukai anda. Kami tidak memberi nasihat cukai, dan tidak boleh menyatakan sama ada invois tertentu layak.</p>

<h2>Kaitan dengan perkhidmatan FDE kami</h2>
<p>Jika anda belum pasti kerja mana yang patut diautomasikan dahulu, lihat <a href="/services/#ai-consultant">khidmat rundingan AI / Forward Deployed Engineer (FDE)</a> kami, atau <a href="/services/">semua perkhidmatan kami</a>. Kami bekerja di dalam perniagaan: mempelajari cara pasukan benar-benar beroperasi, kemudian membantu anda memutuskan di mana AI sesuai, apa yang perlu dibuat dahulu, dan bagaimana — serta boleh membantu pelaksanaannya jika anda mahu.</p>
<p>Ini bukan khidmat memohon geran, dan tidak menjamin bahawa kerja FDE akan menjadi kos yang layak. Hunter Foo Media bukan vendor diluluskan MDEC, dan kami tidak berada dalam mana-mana senarai vendor Belanjawan 2027 yang telah diterbitkan — kerana senarai 2027 sedemikian belum diterbitkan. Untuk gambaran lebih luas tentang kerja kami sebagai Forward Deployed Engineer, baca <a href="/notes/keeping-your-business-in-step-with-ai/">Bagaimana perniagaan boleh kekal seiring dengan AI</a>.</p>
<p>Jika anda ingin menyusun langkah pertama, WhatsApp kami. Anda meluluskan setiap langkah. Kami tidak menjanjikan kedudukan carian, kelulusan geran, atau cadangan daripada alat AI. Yuran melalui sebut harga bertulis.</p>
""" % (ext(BUDGET_SPEECH, "Ucapan Belanjawan 2027"), ext(TOUCH_BM, "ringkasan langkah Belanjawan 2027"), ext(BUDGET_SPEECH, "Ucapan Belanjawan 2027 (PDF)"), ext(TOUCH_BM, "ringkasan langkah BM (PDF)"), ext(TOUCH_EN, "touchpoints Inggeris (PDF)"))

ART4 = {"slug": "budget-2027-malaysia-sme-ai-grant", "date": "2026-11-27",
  "en": {"title": "Budget 2027 Malaysia SME AI grant | MDEC AI Enablement",
         "h1": "Budget 2027 Malaysia SME AI grant: the MDEC AI Enablement Programme",
         "desc": "Budget 2027 Malaysia SME AI grant: the MDEC AI Enablement Programme has RM30 million for 4,000 MSMEs. How to apply is not out; RM7,500 is not official.",
         "lede": "The Budget 2027 Malaysia SME AI grant has been announced under the MDEC AI Enablement Programme, but the amount per business and how to apply have not been published. RM7,500 is not an official figure.",
         "eyebrow": "BUDGET 2027 · AI", "body": ART4_EN, "next": "NEXT STEP", "cta": "Want to sort out what to automate first?",
         "wa": "Hi Hunter, I read your note on the Budget 2027 Malaysia SME AI grant. Our business is: ____", "cta_note": "Malaysian number +60196273143. English or Chinese. Fees by written quote."},
  "zh": {"title": "2027 财政预算案 中小企业 AI 补助与 AI 推行计划｜Hunter Foo Media",
         "h1": "2027 财政预算案 中小企业 AI 补助：AI 推行计划官方说了什么",
         "desc": "2027 财政预算案 中小企业 AI 补助里，AI 推行计划拨了 3,000 万令吉给 4,000 家 PMKS。每家金额和申请办法尚未公布；约 7,500 令吉不是官方数字。",
         "lede": "2027 财政预算案 中小企业 AI 补助里，官方已为 AI 推行计划拨款，但每家能拿多少、怎么申请，都还没公布。约 7,500 令吉不是官方数字。",
         "eyebrow": "预算案 · 企业 AI", "body": ART4_ZH, "next": "下一步", "cta": "想先理清哪项工作适合自动化？",
         "wa": "你好 Hunter，我看了你写的 2027 财政预算案 中小企业 AI 补助。我们的业务是：＿＿", "cta_note": "马来西亚号码 +60196273143。简体中文或英文都行。费用以书面报价为准。"},
  "ms": {"title": "Belanjawan 2027 geran AI PMKS: Program Pendayaan AI",
         "h1": "Belanjawan 2027 geran AI PMKS: apa kata Program Pendayaan AI",
         "desc": "Belanjawan 2027 geran AI PMKS: Program Pendayaan AI ada RM30 juta untuk 4,000 PMKS. Cara mohon belum keluar; RM7,500 bukan angka rasmi.",
         "lede": "Belanjawan 2027 geran AI PMKS telah diumumkan di bawah Program Pendayaan AI, tetapi amaun setiap perniagaan dan cara memohon belum diterbitkan. RM7,500 bukan angka rasmi.",
         "eyebrow": "BELANJAWAN 2027 · AI", "body": ART4_MS, "next": "LANGKAH SETERUSNYA", "cta": "Mahu menyusun kerja mana yang patut diautomasikan?",
         "wa": "Hai Hunter, saya baca catatan anda tentang Belanjawan 2027 geran AI PMKS. Perniagaan kami: ____", "cta_note": "Nombor Malaysia +60196273143. Bahasa Inggeris atau Cina. Yuran melalui sebut harga bertulis."}}

# Fix typo Mahs -> Mahu before writing! I'll set correctly below if I typo.

ART4["faq"] = {
  "en": [
    ("Can I apply for the Budget 2027 Malaysia SME AI grant now?",
     "No. Budget 2027 announced the MDEC AI Enablement Programme, but the amount per business, qualifying costs, eligibility and the application process have not been published. Watch MDEC and the Ministry of Finance for the official rules."),
    ("Is RM7,500 the official amount for each business?",
     "No. That number is only what you get if you divide RM30 million by 4,000 businesses. It is not an official cap or grant size. The same fund also covers training and certifying 5,000 AI professionals."),
    ("What should a business do while waiting for the details?",
     "Start by sorting out which work is worth automating first, and keep your registration documents ready. When the rules are published, you can prepare the application. The plan still works if there is no grant."),
    ("Does this grant apply to businesses in Singapore?",
     "No. These are Malaysian Budget measures for eligible Malaysian MSMEs. We serve businesses in Malaysia and Singapore, but a Singapore business cannot use this programme."),
    ("Are you an MDEC-approved vendor? Can you guarantee approval?",
     "No. Hunter Foo Media is not an MDEC-approved vendor, and we do not promise that any application will be approved, or that our work will be a qualifying cost. No 2027 vendor list has been published yet."),
  ],
  "zh": [
    ("现在可以申请 2027 财政预算案 中小企业 AI 补助吗？",
     "还不能。预算案已宣布 MDEC 的 AI 推行计划，但每家金额、合格开支、申请资格和流程都还没公布。请以 MDEC 和财政部日后发布的官方规则为准。"),
    ("每家是不是 7,500 令吉？",
     "不是。把 3,000 万令吉除以 4,000 家，只是民间算法，不是官方限额或补助额度。同一笔钱还包含培训并认证 5,000 名 AI 专业人员。"),
    ("等细则的时候，企业该先做什么？",
     "先理清哪一项工作适合先自动化，并把登记文件备齐。细则公布后，再准备申请。就算没有补助，这套做法仍然用得上。"),
    ("新加坡的企业能用这项补助吗？",
     "不能。这是马来西亚预算案给符合资格的马来西亚企业的措施。我们服务新马企业，但新加坡的企业不能使用这项计划。"),
    ("你们是 MDEC 认可供应商吗？能保证申请通过吗？",
     "不是，也不能保证。Hunter Foo Media 不是 MDEC 认可供应商。我们不保证申请会获批，也不保证我们的工作一定属于合格开支。2027 年的供应商名单尚未公布。"),
  ],
  "ms": [
    ("Bolehkah saya memohon Belanjawan 2027 geran AI PMKS sekarang?",
     "Tidak. Belanjawan 2027 telah mengumumkan Program Pendayaan AI MDEC, tetapi amaun setiap perniagaan, kos yang layak, kelayakan dan proses permohonan belum diterbitkan. Pantau MDEC dan Kementerian Kewangan untuk peraturan rasmi."),
    ("Adakah RM7,500 amaun rasmi untuk setiap perniagaan?",
     "Tidak. Angka itu hanya hasil RM30 juta dibahagi dengan 4,000 perniagaan. Ia bukan had atau amaun rasmi. Dana yang sama juga merangkumi latihan dan pentauliahan 5,000 profesional AI."),
    ("Apa yang patut dibuat perniagaan sambil menunggu butiran?",
     "Mulakan dengan menyusun kerja mana yang wajar diautomasikan dahulu, dan sediakan dokumen pendaftaran. Apabila peraturan diterbitkan, baharu sediakan permohonan. Rancangan itu tetap berguna walaupun tiada geran."),
    ("Adakah geran ini terpakai kepada perniagaan di Singapura?",
     "Tidak. Ini langkah Belanjawan Malaysia untuk PMKS Malaysia yang layak. Kami berkhidmat untuk perniagaan di Malaysia dan Singapura, tetapi perniagaan Singapura tidak boleh menggunakan program ini."),
    ("Adakah anda vendor diluluskan MDEC? Boleh jamin kelulusan?",
     "Tidak. Hunter Foo Media bukan vendor diluluskan MDEC, dan kami tidak menjamin permohonan akan diluluskan, atau bahawa kerja kami akan menjadi kos yang layak. Senarai vendor 2027 belum diterbitkan."),
  ],
}

def faq_block(lang, a):
    faqs = (a.get("faq") or {}).get(lang) or []
    if not faqs:
        return ""
    heading = {"en": "Common questions", "zh": "常见问题", "ms": "Soalan lazim"}[lang]
    parts = ['<h2 id="faq">%s</h2>' % heading]
    for q, ans in faqs:
        parts.append("<h3>%s</h3>\n<p>%s</p>" % (q, ans))
    return "\n".join(parts) + "\n"


ARTICLES = [
 ART4,
 ART3,
 ART2,
 {"slug": "meta-hiring-ads-singapore-sme", "date": "2026-10-28",
  "en": {"title": "Before Running Meta Hiring Ads in Singapore: What SMEs Should Know | Hunter Foo Media",
         "h1": "What Singapore SMEs should know before running Meta hiring ads",
         "desc": "Meta's Employment ad category, targeting limits, fair job ad wording, simple caption tips, WhatsApp for applicants and fast follow-up. A practical guide for Singapore SMEs.",
         "lede": "Facebook and Instagram can reach people who are not on job portals. Here is what to get right first: Meta's rules, fair wording, the ad itself, and how you reply.",
         "eyebrow": "META ADS · HIRING", "body": ART_EN, "next": "NEXT STEP", "cta": "Planning a hiring ad?",
         "wa": "Hi Hunter, I read your article on Meta hiring ads. We are hiring for: ____ in ____", "cta_note": "Malaysian number +60196273143. English or Chinese. Fees by written quote."},
  "zh": {"title": "新加坡 SME 投 Meta 招聘广告前要知道的事｜Hunter Foo Media",
         "h1": "新加坡 SME 投 Meta 招聘广告前要知道的事",
         "desc": "Meta 就业类特殊广告限制、定位限制、公平招聘文案、简单的图文技巧、用 WhatsApp 接应征者、快速跟进。写给在新加坡招聘的企业的实用指南。",
         "lede": "Facebook 和 Instagram 能碰到不上求职网站的人。投之前先把几件事做对：Meta 的规则、公平的写法、广告本身，以及你怎么回复。",
         "eyebrow": "META 广告 · 招聘", "body": ART_ZH, "next": "下一步", "cta": "准备投招聘广告？",
         "wa": "你好 Hunter，我看了你写的 Meta 招聘广告文章。我们在招：＿＿，地点：＿＿", "cta_note": "马来西亚号码 +60196273143。简体中文或英文都行。费用以书面报价为准。"},
  "ms": {"title": "Sebelum Iklan Kerja Meta di Singapura: Apa PKS Perlu Tahu | Hunter Foo Media",
         "h1": "Apa yang PKS Singapura perlu tahu sebelum menjalankan iklan kerja di Meta",
         "desc": "Kategori iklan Employment Meta, had sasaran, ayat iklan kerja yang adil, tip kapsyen ringkas, WhatsApp untuk pemohon dan susulan pantas. Panduan praktikal untuk PKS Singapura.",
         "lede": "Facebook dan Instagram boleh sampai kepada orang yang tidak membuka portal kerja. Ini yang perlu dibetulkan dahulu: peraturan Meta, ayat yang adil, iklan itu sendiri, dan cara anda membalas.",
         "eyebrow": "IKLAN META · PENGAMBILAN", "body": ART_MS, "next": "LANGKAH SETERUSNYA", "cta": "Merancang iklan kerja?",
         "wa": "Hai Hunter, saya baca artikel anda tentang iklan kerja Meta. Kami mencari: ____ di ____", "cta_note": "Nombor Malaysia +60196273143. Bahasa Inggeris atau Cina. Yuran melalui sebut harga bertulis."}},
]

DATE_FMT = {"en": lambda d: "%d %s %s" % (int(d[8:]), ["January","February","March","April","May","June","July","August","September","October","November","December"][int(d[5:7])-1], d[:4]),
            "zh": lambda d: "%s 年 %d 月 %d 日" % (d[:4], int(d[5:7]), int(d[8:])),
            "ms": lambda d: "%d %s %s" % (int(d[8:]), ["Januari","Februari","Mac","April","Mei","Jun","Julai","Ogos","September","Oktober","November","Disember"][int(d[5:7])-1], d[:4])}
BY = {"en": "By Hunter Foo", "zh": "作者：Hunter Foo", "ms": "Oleh Hunter Foo"}
ALL_LABEL = {"en": "All notes", "zh": "全部笔记", "ms": "Semua catatan"}

def contact(lang, next_, cta, wa, note=""):
    n = '<p>%s</p>' % note if note else ''
    return ('<section class="wrap section contact" id="contact"><p class="eyebrow"><i></i>%s</p><div class="contact-row"><h2>%s</h2><div class="contact-actions">'
            '<a class="button whatsapp" data-wa="%s" href="%s" target="_blank" rel="noopener noreferrer">WhatsApp +60196273143 <span aria-hidden="true">↗</span></a>'
            '<!--email_off--><a class="email-link" href="mailto:hello@hunterfoomedia.com">hello@hunterfoomedia.com <span aria-hidden="true">↗</span></a><!--/email_off-->%s</div></div></section>\n') % (next_, cta, wa, WA, n)

def index_main(lang, p):
    h = INDEX[lang]
    items = "".join('<li><h3><a href="%s/notes/%s/">%s</a></h3><p>%s · %s</p><p>%s</p><p><a href="%s/notes/%s/">%s →</a></p></li>\n' % (
        p, a["slug"], a[lang]["h1"], DATE_FMT[lang](a["date"]), BY[lang], a[lang]["desc"], p, a["slug"], h["read"]) for a in ARTICLES)
    return ('\n<section class="wrap page-intro">\n<p class="crumbs"><a href="/">%s</a> / %s</p>\n<p class="eyebrow"><i></i>%s</p>\n<h1>%s</h1>\n<p class="lede">%s</p>\n</section>\n'
            '<section class="paper"><div class="wrap section prose">\n<ul class="article-list" style="list-style:none;padding-left:0">\n%s</ul>\n</div></section>\n' % (h["crumb"], h["h1"].rstrip(".。"), h["eyebrow"], h["h1"], h["lede"], items)
            + contact(lang, h["next"], h["cta"], h["wa"]))

def article_main(lang, a, p):
    t = a[lang]; h = INDEX[lang]
    return ('\n<article>\n<section class="wrap page-intro">\n<p class="crumbs"><a href="/">%s</a> / <a href="/notes/">%s</a> / %s</p>\n<p class="eyebrow"><i></i>%s</p>\n<h1>%s</h1>\n<p class="lede">%s</p>\n'
            '<p class="crumbs" style="margin-top:18px"><time datetime="%s">%s</time> · %s</p>\n</section>\n'
            '<section class="paper"><div class="wrap section prose">\n%s\n<p class="related"><a href="/notes/">← %s</a>%s<a href="/services/">%s</a></p>\n</div></section>\n</article>\n' % (
            h["crumb"], h["h1"].rstrip(".。"), t["h1"], t["eyebrow"], t["h1"], t["lede"], a["date"], DATE_FMT[lang](a["date"]), BY[lang], t["body"] + faq_block(lang, a), ALL_LABEL[lang],
            "".join('<a href="/notes/%s/">%s</a>' % (b["slug"], b[lang]["h1"]) for b in ARTICLES if b["slug"] != a["slug"]),
            {"en": "Our services", "zh": "看我们的服务", "ms": "Perkhidmatan kami"}[lang])
            + contact(lang, t["next"], t["cta"], t["wa"], t["cta_note"]))
