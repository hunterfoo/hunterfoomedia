# Notes section (URL /notes/; formerly "Articles"): index + article pages (EN / ZH / MS), built by build_i18n.py.
# Write each language natively. No ranking promises, no timelines, no invented numbers, no client names.
WA = "https://wa.me/60196273143"

INDEX = {
 "en": {"title": "Notes on AI Automation and Websites | Hunter Foo Media",
        "desc": "Practical notes for businesses in Malaysia and Singapore on AI automation, websites and keeping pace with AI. Written from real work, no hype.",
        "eyebrow": "NOTES", "h1": "Notes on AI automation and websites", "lede": "Practical notes on AI automation, websites and keeping pace with AI, for businesses in Malaysia and Singapore. Written from what we actually do.",
        "read": "Read the note", "crumb": "Home", "next": "CONTACT", "cta": "Ask us a question", "wa": "Hi Hunter, I read your notes and have a question:"},
 "zh": {"title": "AI 自动化与网站笔记｜Hunter Foo Media",
        "desc": "写给马来西亚与新加坡企业的实用笔记，内容涵盖 AI 自动化、网站，以及如何跟上 AI 的脚步。都从实际工作出发，不吹牛。",
        "eyebrow": "笔记", "h1": "AI 自动化与网站笔记", "lede": "写给马来西亚和新加坡企业的实用笔记：AI 自动化、网站，以及如何跟上 AI 的脚步。都是我们实际在做的事。",
        "read": "阅读全文", "crumb": "首页", "next": "联系", "cta": "有问题直接问", "wa": "你好 Hunter，我看了你的笔记，想问："},
 "ms": {"title": "Catatan Automasi AI dan Laman Web | Hunter Foo Media",
        "desc": "Nota praktikal untuk perniagaan di Malaysia dan Singapura tentang automasi AI, laman web dan cara kekal seiring dengan AI. Ditulis daripada kerja sebenar.",
        "eyebrow": "CATATAN", "h1": "Catatan automasi AI dan laman web", "lede": "Nota praktikal tentang automasi AI, laman web dan cara kekal seiring dengan AI, untuk perniagaan di Malaysia dan Singapura. Berdasarkan kerja yang kami buat sendiri.",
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
<p>Hunter Foo Media plans and runs Meta ads for small businesses in Singapore and Malaysia, including hiring ads: campaign setup, caption and image, the WhatsApp reply flow, and a simple report on what is happening. You approve every ad before it runs. We cannot promise a number of applicants or hires, so the hiring decisions stay with you. Fees are by written quote.</p>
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
<p>Hunter Foo Media 帮新加坡和马来西亚的企业规划和投放 Meta 广告，包括招聘广告：开设广告活动、写文案做图、设好 WhatsApp 回复流程，再给你一份看得懂的简单报告。每条广告上线前都由你确认。我们不能保证有多少人应征或录用；录不录用由你决定。费用以书面报价为准。</p>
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
<p>Hunter Foo Media merancang dan menjalankan iklan Meta untuk perniagaan kecil di Singapura dan Malaysia, termasuk iklan pengambilan pekerja: persediaan kempen, kapsyen dan gambar, aliran balasan WhatsApp, dan laporan ringkas tentang apa yang berlaku. Anda luluskan setiap iklan sebelum ia disiarkan. Kami tidak boleh menjanjikan bilangan pemohon atau pekerja, jadi keputusan pengambilan kekal di tangan anda. Yuran melalui sebut harga bertulis.</p>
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
<p>At Hunter Foo Media, we start with your business, then advise where AI fits and what to do first. Implementation is optional. What we set out to do is: we ease your company's anxiety about AI and help you keep pace with AI.</p>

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
<p>Di Hunter Foo Media, kami bermula dengan perniagaan anda, kemudian menasihati di mana AI sesuai dan apa yang perlu dibuat dahulu. Pelaksanaan adalah pilihan. Apa yang kami ingin buat ialah: meredakan keresahan syarikat anda terhadap AI, dan membantu anda mengikuti rentak AI.</p>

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
<p>Since Budget 2027 came out, quite a few business owners have asked me the same thing: how do I get the Budget 2027 Malaysia SME AI grant? It sounds as if you have to move now, or you will miss it.</p>
<figure class="note-figure">
<img src="/assets/notes/budget-2027-malaysia-sme-ai-grant-inline-1.jpg" width="1200" height="630" alt="A small-business owner in Malaysia messaging or talking with someone about the AI grant after the budget was tabled" loading="lazy">
</figure>

<p>I get that feeling. The budget does include support for smaller businesses that want to use AI, and it sounds like money you can use right away. My view is different. The money is not in companies' hands yet. The rules are not out, and applications are not open. What a company should do first is not fill in a form. It is to get clear about one thing: which piece of work in the company is actually worth automating first.</p>
<p>When I go into a company, I do not start with “which grant are you applying for?”, and I do not start by handing over a new tool. I first watch how the team already works: which tasks keep repeating and eat up the day, which work faces the customer, and which work is internal. Only then do we talk about where AI fits, what to do first, and how. That is how I work as a Forward Deployed Engineer (FDE). If a grant comes later, good. If it does not, this work is still worth doing.</p>
<figure class="note-figure">
<img src="/assets/notes/budget-2027-malaysia-sme-ai-grant-inline-2.jpg" width="1200" height="630" alt="Someone sitting with a small company team, looking at everyday work rather than presenting a slide deck" loading="lazy">
</figure>

<p>On the official numbers, I will only repeat what the government has already written. Budget 2027 set aside 30 million ringgit for MDEC's AI Enablement Programme (Program Pendayaan AI) to help 4,000 MSMEs adopt AI and automate their operations; the same fund also includes training. How much each business may get, and how to apply, have not been published. Some people divide 30 million by 4,000 and get about RM7,500. That is not an official figure. If you want to check, read the %s and the %s yourself.</p>
<p>So that is what I have been telling owners: first get clear about the work you want to do. When the details come out, you can prepare the application. We work with businesses in Malaysia and Singapore, but this grant is only for eligible Malaysian companies. If you are in Singapore and asking the same question, the first step is still the same: decide what you actually want to automate. I am not an MDEC-approved vendor, and I cannot promise that any application will go through. Tax questions are better asked of your tax adviser.</p>
<p>If you are also wondering which work to automate first, message me on WhatsApp, or take a look at our <a href="/services/#ai-consultant">AI consulting / FDE service</a>. We can look at it together. You approve each step. Fees are by written quote.</p>
""" % (ext(BUDGET_SPEECH, "Budget Speech 2027"), ext(TOUCH_EN, "Budget 2027 touchpoints"))

ART4_ZH = """
<p>这些天，2027 年财政预算案一公布，就有不少老板来问我同一件事：2027 财政预算案 中小企业 AI 补助怎么申请？怎样才能拿到？好像不赶快动手，就会错过。</p>
<figure class="note-figure">
<img src="/assets/notes/budget-2027-malaysia-sme-ai-grant-inline-1.jpg" width="1200" height="630" alt="马来西亚中小企业老板在预算案公布后，正跟人问起 AI 补助的事" loading="lazy">
</figure>

<p>我理解这种心情。预算案里确实有给中小企业用 AI 的支持，听起来像一笔可以马上用的钱。可是在我看来，钱还没到企业手上。细则没出来，窗口也还没开。你现在最该做的，不是先写申请，而是先弄清楚：公司里哪一件事，值得先用 AI 来做。</p>
<p>我进到一家企业里，不会先问你想申请哪个补助，也不会先塞一个新工具给你。我会先看你们平时怎么做事：哪些工作天天在重复、最花时间，哪些是对着客户的，哪些是对内的。看清楚了，才谈哪里适合用 AI、先做什么、怎么做。这就是我做 FDE（驻场 AI 工程师）时的做法。补助有最好，没有的话，这件事本身还是该做的。</p>
<figure class="note-figure">
<img src="/assets/notes/budget-2027-malaysia-sme-ai-grant-inline-2.jpg" width="1200" height="630" alt="有人坐在一家小企业的团队旁边，一起看日常怎么做事，而不是在放简报" loading="lazy">
</figure>

<p>讲到数字，我只转述官方已经写下的：预算案给 MDEC 的 AI 推行计划（Program Pendayaan AI）拨了 3,000 万令吉，要帮 4,000 家中小企业用上 AI、把营运自动化；同一笔钱也用来做培训。每家能拿多少、怎么申请，都还没公布。有人把 3,000 万除以 4,000，得出大约 7,500 令吉，那不是官方数字。想核对的，可以直接看%s和%s。</p>
<p>所以我才会跟老板说：先把要做的那件事理清楚。等细则出来再准备申请，不迟。我们服务新马企业，但这笔补助只给马来西亚这边符合资格的企业。新加坡的老板如果也在问，其实重点一样，还是先弄清要做哪一件事。我不是 MDEC 的认可供应商，也不能保证申请一定会过。税务上的问题，去问你的税务顾问就好。</p>
<p>如果你也在想，公司到底该先自动化哪一项工作，欢迎 WhatsApp 我，也可以先看看我们的<a href="/services/#ai-consultant">AI 顾问｜FDE 驻场式陪跑</a>。我们可以一起看。每一步都由你确认。费用以书面报价为准。</p>
""" % (ext(BUDGET_SPEECH, "预算案演词"), ext(TOUCH_BM, "步骤摘要"))

ART4_MS = """
<p>Sejak Belanjawan 2027 diumumkan, ramai juga boss datang tanya saya perkara yang sama: macam mana nak dapat Belanjawan 2027 geran AI PMKS? Macam kalau tak cepat-cepat mohon, akan terlepas.</p>
<figure class="note-figure">
<img src="/assets/notes/budget-2027-malaysia-sme-ai-grant-inline-1.jpg" width="1200" height="630" alt="Seorang pemilik PKS di Malaysia bertanya tentang geran AI selepas belanjawan diumumkan" loading="lazy">
</figure>

<p>Saya faham perasaan tu. Memang ada sokongan dalam belanjawan untuk perniagaan kecil yang nak guna AI, dan bunyinya macam duit yang boleh dipakai terus. Pandangan saya lain. Duit tu belum sampai ke tangan syarikat. Peraturan belum keluar, dan permohonan belum dibuka. Apa yang syarikat patut buat dahulu bukan isi borang. Ia ialah nak jelas: kerja mana dalam syarikat yang benar-benar wajar diautomasikan dahulu.</p>
<p>Bila saya masuk ke suatu syarikat, saya tak mula dengan “geran mana nak dimohon?”, dan saya pun tak mula dengan bagi alat baharu. Saya dulu tengok macam mana pasukan sudah bekerja: kerja mana yang berulang-ulang dan makan masa, mana yang menghadap pelanggan, mana yang dalaman. Lepas tu baru kita cakap di mana AI sesuai, apa dibuat dahulu, dan bagaimana. Itu cara saya kerja sebagai Forward Deployed Engineer (FDE). Kalau geran datang kemudian, bagus. Kalau tak ada pun, kerja ni tetap patut dibuat.</p>
<figure class="note-figure">
<img src="/assets/notes/budget-2027-malaysia-sme-ai-grant-inline-2.jpg" width="1200" height="630" alt="Seseorang duduk bersama pasukan sebuah syarikat kecil, melihat kerja harian, bukan membentang slaid" loading="lazy">
</figure>

<p>Pasal nombor rasmi, saya hanya ulangi apa yang kerajaan sudah tulis. Belanjawan 2027 memperuntukkan 30 juta ringgit untuk Program Pendayaan AI MDEC (AI Enablement Programme) bagi membantu 4,000 PMKS menerima pakai AI dan mengautomasikan operasi; dana yang sama juga merangkumi latihan. Berapa yang boleh diterima setiap perniagaan, dan cara memohon, belum diterbitkan. Ada orang bahagikan 30 juta dengan 4,000, dapat kira-kira RM7,500. Itu bukan angka rasmi. Kalau nak semak, baca sendiri %s dan %s.</p>
<p>Jadi itu yang saya cakap dengan boss: dulu jelas kerja yang nak dibuat. Bila butiran keluar, baru sediakan permohonan. Kami berkhidmat untuk perniagaan di Malaysia dan Singapura, tetapi geran ini hanya untuk syarikat Malaysia yang layak. Kalau anda di Singapura dan tanya soalan yang sama, langkah pertama tetap sama: tentukan apa yang benar-benar nak diautomasikan. Saya bukan vendor diluluskan MDEC, dan tak boleh jamin permohonan mesti lulus. Soalan cukai, tanya penasihat cukai anda.</p>
<p>Kalau anda pun sedang fikir kerja mana yang patut diautomasikan dahulu, WhatsApp saya, atau tengok dulu <a href="/services/#ai-consultant">khidmat rundingan AI / FDE</a> kami. Kita boleh tengok sama-sama. Anda luluskan setiap langkah. Yuran melalui sebut harga bertulis.</p>
""" % (ext(BUDGET_SPEECH, "Ucapan Belanjawan 2027"), ext(TOUCH_BM, "ringkasan langkah"))

ART4 = {"slug": "budget-2027-malaysia-sme-ai-grant", "date": "2026-11-27", "modified": "2026-11-28",
  "cover": {
    "src": "/assets/notes/budget-2027-malaysia-sme-ai-grant-cover.jpg",
    "en": {"alt": "A small-business owner in Malaysia at a desk, looking at a phone after Budget 2027 was tabled",
           "pending": "Cover image to come · 1200×630",
           "caption": "Cover image to come · 1200×630"},
    "zh": {"alt": "马来西亚中小企业老板坐在办公桌前看着手机，像刚听完预算案、正在想 AI 补助的事",
           "pending": "封面图待补 · 1200×630",
           "caption": "封面图待补 · 1200×630"},
    "ms": {"alt": "Seorang pemilik PKS di Malaysia di meja kerja, melihat telefon selepas Belanjawan 2027 diumumkan",
           "pending": "Imej kulit menyusul · 1200×630",
           "caption": "Imej kulit menyusul · 1200×630"},
  },
  "en": {"title": "Budget 2027 Malaysia SME AI grant: don't rush to apply",
         "h1": "Budget 2027 Malaysia SME AI grant: the MDEC AI Enablement Programme isn't here yet",
         "desc": "Budget 2027 Malaysia SME AI grant is out; owners ask me how to apply. My view: the MDEC AI Enablement Programme isn't in hand yet. RM7,500 is not official.",
         "lede": "Since Budget 2027 came out, quite a few business owners have asked me: how do I get the Budget 2027 Malaysia SME AI grant? My view is simple. The money under the MDEC AI Enablement Programme is not in companies' hands yet, so don't rush to apply.",
         "eyebrow": "BUDGET 2027 · AI", "body": ART4_EN, "next": "NEXT STEP", "cta": "Wondering what to automate first?",
         "wa": "Hi Hunter, I read your note on the Budget 2027 Malaysia SME AI grant. Our business is: ____", "cta_note": "Malaysian number +60196273143. English or Chinese. Fees by written quote."},
  "zh": {"title": "2027 财政预算案 中小企业 AI 补助：AI 推行计划还没下来｜Hunter Foo Media",
         "h1": "2027 财政预算案 中小企业 AI 补助：先别问怎么申请",
         "desc": "2027 财政预算案 中小企业 AI 补助一出，不少老板问我怎么申请。我的看法是：AI 推行计划的钱还没下来，企业先把要做的事理清。约 7,500 令吉不是官方数字。",
         "lede": "预算案一出来，最近不少老板问我：2027 财政预算案 中小企业 AI 补助怎么拿？我的看法很简单：AI 推行计划的钱还没到企业手上，先别急着申请。",
         "eyebrow": "预算案 · 企业 AI", "body": ART4_ZH, "next": "下一步", "cta": "也在想公司该先做哪一件事？",
         "wa": "你好 Hunter，我看了你写的 2027 财政预算案 中小企业 AI 补助。我们的业务是：＿＿", "cta_note": "马来西亚号码 +60196273143。简体中文或英文都行。费用以书面报价为准。"},
  "ms": {"title": "Belanjawan 2027 geran AI PMKS: jangan buru-buru mohon",
         "h1": "Belanjawan 2027 geran AI PMKS: Program Pendayaan AI belum sampai",
         "desc": "Belanjawan 2027 geran AI PMKS sudah keluar, boss tanya cara mohon. Pandangan saya: duit Program Pendayaan AI belum sampai. RM7,500 bukan angka rasmi.",
         "lede": "Sejak Belanjawan 2027 keluar, ramai juga boss tanya saya: macam mana nak dapat Belanjawan 2027 geran AI PMKS? Pandangan saya ringkas. Duit di bawah Program Pendayaan AI belum sampai ke tangan syarikat, jadi jangan buru-buru mohon.",
         "eyebrow": "BELANJAWAN 2027 · AI", "body": ART4_MS, "next": "LANGKAH SETERUSNYA", "cta": "Sedang fikir kerja mana yang patut diautomasikan dahulu?",
         "wa": "Hai Hunter, saya baca catatan anda tentang Belanjawan 2027 geran AI PMKS. Perniagaan kami: ____", "cta_note": "Nombor Malaysia +60196273143. Bahasa Inggeris atau Cina. Yuran melalui sebut harga bertulis."}}

ART4["faq"] = {
  "en": [
    ("Can I apply for the Budget 2027 Malaysia SME AI grant now?",
     "Not yet. The MDEC AI Enablement Programme has been announced, but how to apply and how much each business may get have not been published."),
    ("Is RM7,500 the official amount per business?",
     "No. That is only what you get if you divide the total by 4,000. It is not an official figure."),
    ("Can you guarantee approval? Are you an MDEC-approved vendor?",
     "No. I cannot promise that any application will go through, and I am not an MDEC-approved vendor. Tax questions are better asked of your tax adviser."),
  ],
  "zh": [
    ("现在可以申请 2027 财政预算案 中小企业 AI 补助吗？",
     "还不能。AI 推行计划已经宣布了，但怎么申请、每家能拿多少，都还没公布。"),
    ("每家是不是 7,500 令吉？",
     "不是。那只是有人自己把总额除出来的数字，不是官方数字。"),
    ("能保证申请通过吗？你们是 MDEC 认可供应商吗？",
     "不能，也不是。我不能保证申请一定会过，我也不是 MDEC 的认可供应商。税务问题请问你的税务顾问。"),
  ],
  "ms": [
    ("Bolehkah saya memohon Belanjawan 2027 geran AI PMKS sekarang?",
     "Belum. Program Pendayaan AI sudah diumumkan, tetapi cara memohon dan amaun setiap perniagaan belum diterbitkan."),
    ("Adakah RM7,500 amaun rasmi untuk setiap perniagaan?",
     "Tidak. Itu hanya hasil jumlah keseluruhan dibahagi dengan 4,000. Ia bukan angka rasmi."),
    ("Boleh jamin kelulusan? Adakah anda vendor diluluskan MDEC?",
     "Tidak. Saya tidak boleh jamin permohonan mesti lulus, dan saya bukan vendor diluluskan MDEC. Soalan cukai, tanya penasihat cukai anda."),
  ],
}


def cover_block(lang, a):
    c = a.get("cover")
    if not c:
        return ""
    t = c[lang]
    return (
        '<figure class="note-figure note-cover">\n'
        '<img src="%s" width="1200" height="630" alt="%s">\n'
        '</figure>\n' % (c["src"], t["alt"])
    )

def inline_figure(slot, src, alt, pending, caption=""):
    cap = caption or pending
    cap_html = "<figcaption>%s</figcaption>\n" % cap if cap else ""
    return (
        "<!-- IMAGE PLACEHOLDER: %s. Do not generate this image. When the designer delivers the file, replace the inner slot with: "
        '<img src="%s" width="1200" height="630" alt="%s"> -->\n'
        '<figure class="note-figure" data-image-slot="%s" data-src="%s" data-size="1200x630">\n'
        '<div class="note-image-slot" role="img" aria-label="%s"><span>%s</span></div>\n'
        "%s</figure>\n" % (slot, src, alt, slot, src, alt, pending, cap_html)
    )

def faq_block(lang, a):

    faqs = (a.get("faq") or {}).get(lang) or []
    if not faqs:
        return ""
    heading = {"en": "Common questions", "zh": "常见问题", "ms": "Soalan lazim"}[lang]
    parts = ['<h2 id="faq">%s</h2>' % heading]
    for q, ans in faqs:
        parts.append("<h3>%s</h3>\n<p>%s</p>" % (q, ans))
    return "\n".join(parts) + "\n"



ART5_EN = """
<p>Lately owners keep asking me the same thing: everyone is talking about AI, so should I hire an AI engineer? Or buy some software first and let the team figure it out? The tone is usually the same, half in a hurry, half afraid of spending money on something that does not work.</p>

<h2>My view: bring someone in first, then decide what to buy or whom to hire</h2>
<p>I will give my conclusion first. Until you know which job in your company is worth doing with AI first, hiring someone and buying software are both too early. The tools change every month. What is hot today may be forgotten next month. What stays is your own company's work: which tasks repeat every day, which eat the most time, and where things get stuck.</p>
<p>So the first step I suggest is not choosing a tool. It is having someone who understands AI come inside your company and look at the work together with your team.</p>
<figure class="note-figure">
<img src="/assets/notes/what-is-a-forward-deployed-engineer-inline-1.jpg" width="1200" height="630" alt="A small-company team at everyday work: one person answering messages at a desk, one reviewing a whiteboard, and one filing documents" loading="lazy">
</figure>

<h2>What a Forward Deployed Engineer (FDE) is</h2>
<p>FDE stands for Forward Deployed Engineer. The idea is simple: the engineer does not sell you a software package from the outside. They come into the company, work with the team, put AI into your real business, and adjust it to how things actually run.</p>
<p>That is different from buying a tool and learning it yourself. The tool is off the shelf. Your business is not. Someone has to sit alongside you in the middle and match them up, one piece at a time.</p>

<h2>What I look at first when I go into a company in Malaysia or Singapore</h2>
<p>I do not start by asking which AI you want to use, and I do not start by handing you a new tool. I start by watching how your team already works.</p>
<p>I like to look at a company in two halves. One half faces customers: the website, social media, replying to enquiries. The other half runs inside: organising documents, following up on progress, managing schedules. Once it is clear which tasks repeat every day and take the most time, we talk about where AI fits, what to do first, and how to do it.</p>
<figure class="note-figure">
<img src="/assets/notes/what-is-a-forward-deployed-engineer-inline-2.jpg" width="1200" height="630" alt="Someone sitting with a colleague at a desk, looking at a laptop and making notes on paper rather than presenting a slide deck" loading="lazy">
</figure>
<p>Quite often, the job that should come first is not the one the owner had in mind at the start.</p>

<h2>You can start with advice only, and nothing goes out to customers without your approval</h2>
<p>Many owners worry that once someone comes in, they have to change everything. You do not. You can start with advice only. We hold one consulting meeting a month, and go through where AI fits, what to do first and how. Whether to go on to hands-on implementation is your choice. It is optional.</p>
<p>There is one rule I hold firmly: anything that goes out to your customers is approved by you first. AI drafts, a person confirms. That does not change.</p>

<h2>How this differs from hiring a full-time AI person</h2>
<p>I am not saying hiring someone full-time is wrong. If your company already knows exactly what it wants to build, and there is enough work to keep one person busy every day, hiring is reasonable.</p>
<p>For many businesses, though, the problem is earlier than that: they have not yet worked out which job to do. At that stage, bringing someone in to build everything can mean finding out halfway that the direction was wrong. The FDE way is to clear up the direction first, and then decide whether to hire, and whom. With the order right, money and time are less likely to be wasted.</p>

<h2>If you are asking the same question</h2>
<p>If you are also wondering which job in your company to do first, talk to me. You can message me on WhatsApp, or take a look at our <a href="/services/#ai-consultant">AI consulting / FDE service</a>. We look at it together, and you approve each step.</p>
<p>To be clear: we do not promise Google rankings, and we do not promise that AI tools will recommend you. Fees are by written quote.</p>
"""

ART5_ZH = """
<p>最近常有老板这样问我：现在大家都在谈 AI，我是不是该请一个 AI 工程师进来？还是先买一套软件，让团队自己摸索？问的人语气都差不多，一半是着急，一半是怕花了钱没用。</p>

<h2>我的看法：先让人进场，再决定买不买、请不请</h2>
<p>我会先讲结论：在你还没弄清楚公司里哪一件事值得先用 AI 来做之前，请人和买软件都太早。工具每个月都在变，今天火的明天可能就没人用了。会一直在的，是你公司自己的工作：哪些天天重复、哪些最花时间、哪里卡住。</p>
<p>所以我建议的第一步，不是选工具，而是让一个懂 AI 的人，进到你的公司里，跟你的团队一起看。</p>
<figure class="note-figure">
<img src="/assets/notes/what-is-a-forward-deployed-engineer-inline-1.jpg" width="1200" height="630" alt="一家小企业的团队在做日常工作：有人在桌前回复消息，有人看着白板，有人在整理文件" loading="lazy">
</figure>

<h2>驻场 AI 工程师（FDE）是什么</h2>
<p>FDE 是 Forward Deployed Engineer 的缩写，我们叫它驻场 AI 工程师。意思很直白：工程师不是站在外面卖你一套软件，而是进到企业里面，跟团队一起做，把 AI 放进你真实的业务里，并按实际情况调整。</p>
<p>这跟「买一个工具，然后自己学」是两回事。工具是现成的，你的业务不是。中间那一段，要有人坐在旁边，一件一件对上去。</p>

<h2>我进一家新马企业，会先看什么</h2>
<p>我不会一上来就问你要用哪个 AI，也不会先塞一个新工具给你。我会先看你们平时怎么做事。</p>
<p>我习惯把一家企业分成两边来看：一边是对着客户的，比如网站、社交媒体、回复客户；另一边是对内的，比如整理文件、跟进进度、安排日程。先看清楚哪几件事天天在重复、最花时间，再谈哪里适合用 AI、先做什么、怎么做。</p>
<figure class="note-figure">
<img src="/assets/notes/what-is-a-forward-deployed-engineer-inline-2.jpg" width="1200" height="630" alt="有人坐在同事旁边，一起看着笔记本电脑，在纸上做笔记，而不是在放简报" loading="lazy">
</figure>
<p>很多时候，最该先做的那件事，跟老板一开始想的不一样。</p>

<h2>可以先只做顾问，发出去的内容要你批准</h2>
<p>很多老板担心的是：一请人进来，就得整套换。其实不用。你可以先只做顾问：我们每月开一次顾问会议，把哪里适合用 AI、先做什么、怎么做讲清楚。要不要落地执行，是你的选择，可选的。</p>
<p>另外有一条我很坚持：任何会发给客户的内容，都要先经你批准才发出去。AI 起草，人确认，这一点不会变。</p>

<h2>和请一个全职 AI 人员有什么不一样</h2>
<p>我不是说请全职的人不好。如果你的企业已经很清楚自己要做什么，而且有足够的事让一个人天天做，那请一个人是合理的。</p>
<p>但是对不少企业来说，问题出在更前面：还没弄清楚要做哪一件事。这个阶段，先请一个人进来做完整套，容易做到一半发现方向不对。驻场的做法，是先把方向理清楚，再决定要不要请人、请什么样的人。顺序对了，钱和时间都比较不容易白花。</p>

<h2>如果你也在问这件事</h2>
<p>如果你也在想，公司到底该先做哪一件事，可以先跟我聊聊。你可以直接 WhatsApp 我，也可以先看看我们的 <a href="/services/#ai-consultant">AI 顾问｜FDE 驻场式陪跑</a>。我们一起看，每一步都由你确认。</p>
<p>先说清楚：我们不保证 Google 排名，也不保证 AI 工具一定会推荐你。费用以书面报价为准。</p>
"""

ART5_MS = """
<p>Kebelakangan ini ramai boss tanya saya soalan yang sama: semua orang bercakap tentang AI, jadi patut ke saya upah jurutera AI? Atau beli perisian dahulu dan biar pasukan cuba sendiri? Nada mereka biasanya sama, separuh gelisah, separuh takut membazir duit untuk sesuatu yang tak menjadi.</p>

<h2>Pandangan saya: bawa orang masuk dahulu, baru putuskan nak beli atau upah</h2>
<p>Saya beri kesimpulan dahulu. Selagi anda belum pasti kerja mana dalam syarikat yang patut dibuat dengan AI dahulu, upah orang dan beli perisian kedua-duanya terlalu awal. Alat berubah setiap bulan. Yang hangat hari ini mungkin dilupakan bulan depan. Yang kekal ialah kerja syarikat anda sendiri: tugas mana yang berulang setiap hari, mana yang paling memakan masa, dan di mana ia tersekat.</p>
<p>Jadi langkah pertama yang saya cadangkan bukan memilih alat. Ia ialah membawa seseorang yang faham AI masuk ke dalam syarikat anda dan melihat kerja itu bersama pasukan anda.</p>
<figure class="note-figure">
<img src="/assets/notes/what-is-a-forward-deployed-engineer-inline-1.jpg" width="1200" height="630" alt="Pasukan sebuah syarikat kecil sedang buat kerja harian: seorang membalas mesej di meja, seorang melihat papan putih, dan seorang menyusun dokumen" loading="lazy">
</figure>

<h2>Apa itu Forward Deployed Engineer (FDE)</h2>
<p>FDE bermaksud Forward Deployed Engineer, iaitu jurutera AI yang ditempatkan di tapak. Maksudnya mudah: jurutera itu tidak menjual pakej perisian dari luar. Dia masuk ke dalam syarikat, bekerja bersama pasukan, meletakkan AI dalam perniagaan sebenar anda, dan melaraskannya mengikut cara kerja yang sebenar.</p>
<p>Ini lain daripada beli alat dan belajar sendiri. Alat itu sedia ada. Perniagaan anda tidak. Di tengah-tengah itu, perlu ada orang duduk di sebelah anda dan padankan keduanya, sekeping demi sekeping.</p>

<h2>Apa yang saya tengok dahulu bila masuk syarikat di Malaysia atau Singapura</h2>
<p>Saya tidak mulakan dengan tanya AI mana yang anda mahu guna, dan saya tidak mulakan dengan hulur alat baharu. Saya mulakan dengan melihat bagaimana pasukan anda sudah bekerja.</p>
<p>Saya suka lihat sebuah syarikat dalam dua bahagian. Satu bahagian menghadap pelanggan: laman web, media sosial, membalas pertanyaan. Satu lagi berjalan di dalam: menyusun dokumen, menyusul perkembangan, mengurus jadual. Bila sudah jelas tugas mana yang berulang setiap hari dan paling memakan masa, barulah kita bincang di mana AI sesuai, apa dibuat dahulu, dan bagaimana.</p>
<figure class="note-figure">
<img src="/assets/notes/what-is-a-forward-deployed-engineer-inline-2.jpg" width="1200" height="630" alt="Seseorang duduk bersama rakan sekerja di meja, melihat komputer riba dan membuat nota di atas kertas, bukan membentang slaid" loading="lazy">
</figure>
<p>Selalunya, kerja yang patut dibuat dahulu bukan yang boss fikirkan pada mulanya.</p>

<h2>Anda boleh bermula dengan nasihat sahaja, dan tiada apa dihantar kepada pelanggan tanpa kelulusan anda</h2>
<p>Ramai boss risau bila orang masuk, semua kena ditukar. Tak perlu. Anda boleh bermula dengan nasihat sahaja. Kami adakan satu mesyuarat perunding sebulan dan bincang di mana AI sesuai, apa dibuat dahulu dan bagaimana. Sama ada mahu teruskan dengan pelaksanaan secara langsung, itu pilihan anda. Ia pilihan, bukan kewajipan.</p>
<p>Ada satu peraturan yang saya pegang kuat: apa-apa yang dihantar kepada pelanggan anda, anda luluskan dahulu. AI merangka, manusia mengesahkan. Itu tidak berubah.</p>

<h2>Apa bezanya dengan upah seorang pekerja AI sepenuh masa</h2>
<p>Saya tidak kata upah orang sepenuh masa itu salah. Kalau syarikat anda sudah tahu dengan jelas apa yang mahu dibina, dan ada cukup kerja untuk sibukkan seorang setiap hari, upah memang munasabah.</p>
<p>Tetapi bagi banyak perniagaan, masalahnya lebih awal: belum tahu kerja mana yang patut dibuat. Pada peringkat itu, membawa orang masuk untuk bina semuanya boleh bermakna tersedar separuh jalan yang arahnya salah. Cara FDE ialah jelaskan arah dahulu, kemudian putuskan sama ada nak upah, dan siapa. Bila urutannya betul, duit dan masa kurang kemungkinan terbazir.</p>

<h2>Kalau anda juga tanya soalan yang sama</h2>
<p>Kalau anda juga sedang fikir kerja mana dalam syarikat patut dibuat dahulu, bincanglah dengan saya. Anda boleh mesej saya di WhatsApp, atau lihat <a href="/services/#ai-consultant">perkhidmatan perundingan AI / FDE</a> kami. Kita lihat bersama, dan anda luluskan setiap langkah.</p>
<p>Supaya jelas: kami tidak janji kedudukan Google, dan kami tidak janji alat AI akan mencadangkan anda. Yuran melalui sebut harga bertulis.</p>
"""

ART5 = {"slug": "what-is-a-forward-deployed-engineer", "date": "2026-12-06",
  "cover": {
    "src": "/assets/notes/what-is-a-forward-deployed-engineer-cover.jpg",
    "en": {"alt": "Three colleagues sit around a desk with a laptop facing them, looking together at process diagrams on paper"},
    "zh": {"alt": "三位同事围坐在办公桌前，笔记本电脑朝向他们，一起看着纸上的流程图"},
    "ms": {"alt": "Tiga rakan sekerja duduk di sekeliling meja dengan komputer riba menghadap mereka, bersama-sama melihat carta proses di atas kertas"},
  },
  "en": {"title": "Bosses ask if they should hire an AI engineer. My take: start with an FDE | Hunter Foo Media",
         "h1": "Bosses ask if they should hire an AI engineer",
         "desc": "Many owners ask whether they should hire an AI engineer or buy software first. Hunter Foo on the Forward Deployed Engineer (FDE): someone who works inside your company, finds the one job worth doing first, and only then talks tools.",
         "lede": "Lately owners keep asking me: to keep up with AI, should I hire an AI engineer, or buy a piece of software first? My view is to bring someone inside the company first, work out which one job to do, and only then decide what to buy and who to hire.",
         "eyebrow": "AI · BUSINESS", "body": ART5_EN, "next": "NEXT STEP", "cta": "Wondering what to automate first?",
         "wa": "Hi Hunter, I read your note on whether to hire an AI engineer. Our business is: ____", "cta_note": "Malaysian number +60196273143. English or Chinese. Fees by written quote."},
  "zh": {"title": "老板问我要不要请一个 AI 工程师：先让驻场的人进场一起做｜Hunter Foo Media",
         "h1": "老板问我要不要请一个 AI 工程师",
         "desc": "不少老板问我，要跟上 AI，该请一个 AI 工程师，还是先买一套软件。Hunter Foo 谈驻场 AI 工程师（FDE）：进到企业里一起做，先看哪件事值得做，再谈工具。",
         "lede": "最近常有老板问我：要跟上 AI，是不是该请一个 AI 工程师，或者先买一套软件？我的看法是，先让一个人进到公司里，看清楚该做哪一件事，再决定买什么、请谁。",
         "eyebrow": "AI · 企业", "body": ART5_ZH, "next": "下一步", "cta": "也在想公司该先做哪一件事？",
         "wa": "你好 Hunter，我看了你写的「要不要请一个 AI 工程师」。我们的业务是：＿＿", "cta_note": "马来西亚号码 +60196273143。简体中文或英文都行。费用以书面报价为准。"},
  "ms": {"title": "Boss tanya, patut ke upah jurutera AI? Pendapat saya: mula dengan FDE | Hunter Foo Media",
         "h1": "Boss tanya saya, patut ke upah jurutera AI?",
         "desc": "Ramai pemilik tanya sama ada patut upah jurutera AI atau beli perisian dahulu. Hunter Foo tentang Forward Deployed Engineer (FDE): orang yang bekerja di dalam syarikat anda, cari satu kerja yang patut dibuat dahulu, barulah bincang alat.",
         "lede": "Kebelakangan ini ramai boss tanya saya: untuk kekal seiring dengan AI, patut ke upah jurutera AI, atau beli perisian dahulu? Pandangan saya, bawa seseorang masuk ke dalam syarikat dahulu, cari satu kerja yang patut dibuat, kemudian barulah putuskan nak beli apa dan upah siapa.",
         "eyebrow": "AI · PERNIAGAAN", "body": ART5_MS, "next": "LANGKAH SETERUSNYA", "cta": "Sedang fikir kerja mana yang patut diautomasikan dahulu?",
         "wa": "Hai Hunter, saya baca catatan anda tentang patut ke upah jurutera AI. Perniagaan kami: ____", "cta_note": "Nombor Malaysia +60196273143. Bahasa Inggeris atau Cina. Yuran melalui sebut harga bertulis."}}



ART6_EN = """
<p>A few more AI updates were forwarded to me this week. I will not start with which tool a Malaysian business should buy. These are checks an owner can run today.</p>

<h2>Who approves a quote before it goes out</h2>
<p>In many Malaysian businesses, the same details from a WhatsApp price request are typed into another form. Covera, a US YC F26 company, fills in insurers' websites for brokers; the founder self-reports US$650,000 in annual recurring revenue in four months. The open-source CRM Kylon lets AI agents run follow-ups, but nothing goes out until a person presses Send; the company says the share of decisions people had to step in on fell from 69% to 13%. You can do two things today: take one quote you just sent and see whether the same details were typed in again; then ask the vendor whether automatic sending can be switched off, so a person must confirm. I hold the same rule when I work with a business.</p>

<h2>Whether a promise on the call was followed up</h2>
<p>Customer calls in Malaysia often mix Mandarin, Malay and English. A third party measured a 1.95% word error rate for MAI-Transcribe-2.5 at US$0.10 per hour of audio; Vercel says it supports more than 60 languages and transcribes one hour in under six seconds. Those figures do not state accuracy for these languages separately. To use it in Malaysia, test it on a recording of your own call: can it surface a promise made in the morning that nobody followed up? If the transcript looks complete but does not match, don't use it yet.</p>

<h2>If a file is edited, can you see the change?</h2>
<p>AWS's Quick Docs preview lets people and agents finish a document together. AWS itself says each change shows who made it and where the information came from. One question for the vendor is enough: if an agent edits a file, can I see every change? If they cannot show you, don't use it.</p>

<h2>If a new feature lands in the group chat, don't switch it on yet</h2>
<p>OpenAI says Dots will be included in the Plus, Pro, Business and Enterprise plans and is rolling out globally, but the original post does not say what it does. Read the official description first, and decide what company data it may touch, before you turn it on.</p>

<h2>Will regular customers still find you in an AI answer?</h2>
<p>Google has merged Preferred Sources and Discover follows into Favorites. Officially, saving a site once applies across Top Stories, AI Overviews, AI Mode and Discover. Google says people are about twice as likely to click sites they picked, and that Preferred Sources usage grew more than sevenfold this year. What a Malaysian business can do today is not add a button first. Ask one regular customer whether they would save your site. If they would not, write content worth saving.</p>
<p>At Hunter Foo Media, we start with your business, then advise where AI fits. Implementation is optional. What we set out to do is: we ease your company's anxiety about AI and help you keep pace with AI.</p>

<h2>Where to start</h2>
<p>If you want to run through these checks, look at <a href="/services/">what we offer</a>, or message me on WhatsApp. If you are in Singapore and the situation is close, you can also talk to me. You approve each step. We do not promise search rankings or recommendations from AI tools. Fees are by written quote.</p>

<h2>Notes on availability</h2>
<p>Covera is confirmed for the US market only, not yet in Malaysia or Singapore. Kylon is open source; it is untested on a firm's own inbox and process in both countries. MAI does not state accuracy separately for Mandarin, Malay or mixed Chinese-English. AWS Quick preview regions include the United States, Europe and Sydney, not Malaysia or Singapore; pricing from US$3 per user per month is from a third-party summary, and pricing in both countries is unconfirmed. Whether Dots is already available in Malaysia or Singapore has not been confirmed country by country. Google's developer documentation says Favorites in Top Stories is available globally in languages where Google Search is offered, and in AI Overviews and AI Mode only where those features exist; I have not clicked through a Malaysian or Singapore account item by item. The revenue, intervention and measurement figures above are relayed from the sources named next to them.</p>
"""

ART6_ZH = """
<p>这周又转来几条 AI 更新。我先不谈马来西亚企业该买哪一个，而是这几件老板今天就能核对的事。</p>

<h2>报价发出去之前，谁点头</h2>
<p>马来西亚很多企业还在把 WhatsApp 里的同一份资料，再打进另一份表格。美国 YC F26 的 Covera 做的是代填各家保险公司的网站，创始人自报四个月 65 万美元年经常性收入；开源 CRM Kylon 则是销售跟进可以让 AI 跑，但要等人按了发送才出去，公司自报要人插手的决定从 69% 降到 13%。你今天就可以做两件事：拿出一封刚发出去的报价，看同样的资料有没有再打一遍；再问卖方，发出去之前能不能关掉自动发送，必须由人确认。我跟企业一起做，也守这一条。</p>

<h2>电话里答应过的事，下午有没有人跟</h2>
<p>马来西亚的客户电话常常是华文、马来文、英语夹在一起。第三方测 MAI-Transcribe-2.5 词错误率 1.95%，每小时音频 0.10 美元；Vercel 称支持 60 多种语言，一小时不到 6 秒能转完。这些数字没有单独说明这几种语言的准确度。要在马来西亚用，先拿自己的通话录音试一段：能不能把早上答应过、还没人跟的事找出来。稿子看起来完整但对不上，就先别用。</p>

<h2>文件被改了，能不能看见</h2>
<p>AWS 的 Quick Docs 预览让人和 agent 一起改文件，AWS 自己写了：每一处改动会标出是谁改的、资料从哪来。问卖方一句就够：agent 改了文件，我能不能看见每一笔改动？不能看见，就不要用。</p>

<h2>群里转发的新功能，先别急着开</h2>
<p>OpenAI 说 Dots 会进 Plus、Pro、Business 和 Enterprise，并称全球陆续开放，但原帖没说它具体做什么。先把官方说明读完，想清楚它会碰到公司哪些资料，再决定开不开。</p>

<h2>常来的客户，在 AI 里还找不找得到你</h2>
<p>Google 把 Preferred Sources 和 Discover 的关注合并成 Favorites，官方说收藏一次会在 Top Stories、AI Overviews、AI Mode 和 Discover 里生效。Google 称用户对自己选过的网站，点击意愿大约高一倍，Preferred Sources 今年使用量增长超过七倍。马来西亚企业今天能做的，不是先加一个按钮，而是问一位常来的客户：他愿不愿意收藏你的网站。若他觉得没什么可收藏的，先把内容写到值得收藏。</p>
<p>我们在 Hunter Foo Media 做的，是先看你的业务，再建议哪里适合用 AI；落地执行是可选的。我们要做的是：解决企业对 AI 的焦虑，帮你跟上 AI 的脚步。</p>

<h2>从哪里开始</h2>
<p>如果你也想核对这些事，可以先看我们的<a href="/services/">服务介绍</a>，或直接 WhatsApp 我。新加坡的企业如果情况接近，也可以找我聊。每一步都由你确认。我们不保证搜索排名，也不保证会被 AI 工具推荐。费用以书面报价为准。</p>

<h2>核对说明</h2>
<p>Covera 目前只确认在美国，马来西亚和新加坡都还未确认可用。Kylon 是开源的，放到两边企业自己的邮箱和流程里好不好用，都还未验证。MAI 对华文、马来文和中英夹杂的准确度没有单独说明。AWS Quick 预览列出的区域有美国、欧洲和悉尼，没有马来西亚和新加坡；每用户每月 3 美元起是第三方整理，两边售价都未确认。Dots 是否已在马来西亚或新加坡可用，尚未逐国确认。Google 开发者文档写，Top Stories 里的 Favorites 在 Google 搜索有提供的语言里全球可用，AI Overviews 和 AI Mode 只在这些功能本身开放的地方出现；我还没有在马来西亚或新加坡账号里逐项点开确认。上面的收入、降幅和测量数字，都按旁边标注的来源转述。</p>
"""

ART6_MS = """
<p>Beberapa kemas kini AI dihantar kepada saya lagi minggu ini. Saya tidak mula dengan alat mana yang patut dibeli oleh perniagaan di Malaysia. Ini semakan yang boss boleh buat hari ini.</p>

<h2>Siapa lulus sebut harga sebelum ia dihantar</h2>
<p>Dalam banyak perniagaan di Malaysia, butiran yang sama daripada permintaan harga di WhatsApp ditaip ke dalam borang lain. Covera, syarikat YC F26 di Amerika Syarikat, mengisi laman web syarikat insurans untuk broker; pengasas sendiri laporkan hasil berulang tahunan 650,000 dolar AS dalam empat bulan. CRM sumber terbuka Kylon membiarkan agent AI jalankan susulan, tetapi tiada apa dihantar sehingga seseorang tekan Hantar; syarikat itu kata bahagian keputusan yang orang terpaksa campur tangan merosot daripada 69% kepada 13%. Anda boleh buat dua perkara hari ini: ambil satu sebut harga yang baru dihantar, tengok data yang sama ditaip sekali lagi atau tidak; kemudian tanya penjual, hantaran automatik boleh dimatikan atau tidak, supaya orang mesti sahkan. Saya pegang peraturan yang sama bila bekerja dengan perniagaan.</p>

<h2>Janji dalam panggilan, petang tadi ada siapa susul atau tidak</h2>
<p>Panggilan pelanggan di Malaysia kerap campur Mandarin, bahasa Melayu dan Inggeris. Pihak ketiga ukur kadar ralat perkataan 1.95% untuk MAI-Transcribe-2.5 pada 0.10 dolar AS sejam audio; Vercel kata ia menyokong lebih 60 bahasa dan mentranskripsi satu jam dalam masa kurang enam saat. Angka itu tidak nyatakan ketepatan bahasa-bahasa ini secara berasingan. Nak guna di Malaysia, cuba dahulu pada rakaman panggilan anda sendiri: boleh ke ia paparkan janji pagi tadi yang belum ada siapa susul? Jika transkrip nampak lengkap tetapi tak sepadan, jangan guna lagi.</p>

<h2>Jika fail disunting, boleh ke anda nampak perubahan?</h2>
<p>Pratonton Quick Docs AWS membiarkan orang dan agent siapkan dokumen bersama. AWS sendiri tulis setiap perubahan tunjukkan siapa yang membuatnya dan dari mana maklumat itu datang. Satu soalan kepada penjual sudah cukup: jika agent sunting fail, boleh ke saya nampak setiap perubahan? Jika mereka tak dapat tunjukkan, jangan guna.</p>

<h2>Jika ciri baharu masuk grup, jangan buru-buru hidupakan</h2>
<p>OpenAI kata Dots akan dimasukkan dalam pelan Plus, Pro, Business dan Enterprise dan sedang dilancarkan di seluruh dunia, tetapi kiriman asal tidak nyatakan apa yang ia lakukan. Baca penerangan rasmi dahulu, dan putuskan data syarikat mana yang mungkin terjejas, sebelum anda menghidupkannya.</p>

<h2>Pelanggan tetap, masih ke mereka jumpa anda dalam jawapan AI?</h2>
<p>Google telah gabungkan Preferred Sources dan follow Discover menjadi Favorites. Secara rasmi, simpan laman sekali, ia terpakai merentas Top Stories, AI Overviews, AI Mode dan Discover. Google kata orang kira-kira dua kali lebih berkemungkinan klik laman yang mereka pilih, dan penggunaan Preferred Sources tahun ini meningkat lebih tujuh kali ganda. Apa yang perniagaan di Malaysia boleh buat hari ini bukan tambah butang dahulu. Tanya seorang pelanggan tetap, dia mahu simpan laman anda atau tidak. Jika tidak, tulis kandungan yang berbaloi disimpan.</p>
<p>Di Hunter Foo Media, kami bermula dengan perniagaan anda, kemudian nasihat di mana AI sesuai. Pelaksanaan adalah pilihan. Apa yang kami ingin buat ialah: meredakan keresahan syarikat anda terhadap AI, dan membantu anda mengikuti rentak AI.</p>

<h2>Di mana hendak bermula</h2>
<p>Jika anda juga nak buat semakan ini, lihat <a href="/services/">apa yang kami tawarkan</a>, atau mesej saya di WhatsApp. Jika anda di Singapura dan keadaannya dekat, anda juga boleh berbincang dengan saya. Anda luluskan setiap langkah. Kami tidak menjanjikan kedudukan carian atau cadangan daripada alat AI. Yuran melalui sebut harga bertulis.</p>

<h2>Nota ketersediaan</h2>
<p>Covera hanya disahkan untuk pasaran Amerika Syarikat, belum di Malaysia atau Singapura. Kylon sumber terbuka; ia belum diuji pada peti masuk dan proses syarikat di kedua-dua negara. MAI tidak nyatakan ketepatan secara berasingan untuk Mandarin, bahasa Melayu atau campur Cina-Inggeris. Wilayah pratonton AWS Quick merangkumi Amerika Syarikat, Eropah dan Sydney, bukan Malaysia atau Singapura; harga mulai 3 dolar AS setiap pengguna sebulan datang daripada ringkasan pihak ketiga, dan harga di kedua-dua negara belum disahkan. Sama ada Dots sudah tersedia di Malaysia atau Singapura belum disahkan negara demi negara. Dokumentasi pembangun Google menyatakan Favorites dalam Top Stories tersedia di seluruh dunia dalam bahasa di mana Google Search ditawarkan, dan dalam AI Overviews serta AI Mode hanya di tempat ciri-ciri itu wujud; saya belum buka akaun Malaysia atau Singapura satu per satu untuk mengesahkannya. Angka hasil, campur tangan dan pengukuran di atas disampaikan daripada sumber yang dinyatakan di sebelahnya.</p>
"""

ART6 = {"slug": "decisions-a-malaysian-boss-already-makes", "date": "2026-12-07",
  "en": {"title": "Checks a Malaysian Business Owner Can Run Today | Hunter Foo Media",
         "h1": "Checks a Malaysian business owner can run today",
         "desc": "Who approves a quote before it goes out, whether a promise on a call was followed up, and whether you can see what changed in a file. Checks a Malaysian owner can run today, without chasing a new tool first.",
         "lede": "A few more AI updates were forwarded to me this week. I will not start with which tool a Malaysian business should buy. These are checks an owner can run today.",
         "eyebrow": "AI · THIS WEEK", "body": ART6_EN, "next": "NEXT STEP", "cta": "Want to run through these checks?",
         "wa": "Hi Hunter, I read your note on checks a Malaysian business owner can run today. Our business is: ____", "cta_note": "Malaysian number +60196273143. English or Chinese. Fees by written quote."},
  "zh": {"title": "马来西亚老板今天就能核对的几件事｜Hunter Foo Media",
         "h1": "马来西亚老板今天就能核对的几件事",
         "desc": "报价发出去之前谁点头、电话里答应过的事有没有人跟、文件改了能不能看见。马来西亚老板今天就能核对，不必先追新工具。",
         "lede": "这周又转来几条 AI 更新。我先不谈马来西亚企业该买哪一个，而是这几件老板今天就能核对的事。",
         "eyebrow": "AI · 本周观察", "body": ART6_ZH, "next": "下一步", "cta": "也想核对这些事？",
         "wa": "你好 Hunter，我看了你写的「马来西亚老板今天就能核对的几件事」。我们的业务是：＿＿", "cta_note": "马来西亚号码 +60196273143。简体中文或英文都行。费用以书面报价为准。"},
  "ms": {"title": "Semakan Yang Boss di Malaysia Boleh Buat Hari Ini | Hunter Foo Media",
         "h1": "Semakan yang boss di Malaysia boleh buat hari ini",
         "desc": "Siapa lulus sebut harga sebelum dihantar, janji dalam panggilan ada siapa susul atau tidak, dan perubahan dalam fail nampak atau tidak. Semakan yang boss di Malaysia boleh buat hari ini, tanpa kejar alat baharu dahulu.",
         "lede": "Beberapa kemas kini AI dihantar kepada saya lagi minggu ini. Saya tidak mula dengan alat mana yang patut dibeli oleh perniagaan di Malaysia. Ini semakan yang boss boleh buat hari ini.",
         "eyebrow": "AI · MINGGU INI", "body": ART6_MS, "next": "LANGKAH SETERUSNYA", "cta": "Nak buat semakan ini juga?",
         "wa": "Hai Hunter, saya baca catatan anda tentang semakan yang boss di Malaysia boleh buat hari ini. Perniagaan kami: ____", "cta_note": "Nombor Malaysia +60196273143. Bahasa Inggeris atau Cina. Yuran melalui sebut harga bertulis."}}


PQC = "https://openai.com/index/joint-statement-post-quantum-cryptography/"
GPQC = "https://blog.google/innovation-and-ai/technology/safety-security/post-quantum-cryptography-statement/"
MSPQC = "https://news.microsoft.com/microsoft-responds/2026/12/18/microsoft-responds-to-ai-advances-with-an-accelerated-post-quantum-cryptography-timeline/"
MYLIMIT = "https://www.maybank.com/en/news/2026/12/19/transaction-limit-digital-payments-security.page"
BNMSEC = "https://www.bnm.gov.my/news/strengthening-the-resilience-of-our-systems/"

ART7_ZH = """
<p>12 月有两件安全相关的事：科技巨头联署催促迁移后量子密码，马来西亚银行给 DuitNow 等设了每笔 RM10,000 的临时上限。我想借这两件事，讲清楚个人自己搭的工作流，和企业级系统差在哪里。</p>

<h2>两件事，没有已证实的关联</h2>
<p>12 月 2 日，%s，支持尽快迁移到美国 NIST 的后量子密码标准。起因之一是 Anthropic 11 月 30 日公布的一项格密码理论研究。Anthropic 和评审专家都说明，这项结果对现在使用中的系统没有实际影响。12 月 18 日，%s把关键产品和服务迁移到混合后量子密码的目标，从 2029 年提前到 2027 年底；%s 的目标是 2029 年。</p>
<p>另一件事在马来西亚。从 12 月 19 日起，%s 对 DuitNow Transfer、DuitNow QR 和共享 ATM 网络即时转账，设了临时每笔 RM10,000 上限，个人和企业客户都适用，直到另行通知。公开原因是国家安全委员会把全国网络威胁级别从「中等」调高到「戒备」，12 月 24 日生效。%s也发公告说明银行体系安全。</p>
<p>目前没有任何官方来源把这两件事连在一起。两件事也都不代表现在的加密或密码已经被攻破。</p>

<h2>个人搭的工作流，跑通那一天是好的</h2>
<p>现在一个人订一个 AI 工具，就能用对话的方式搭出工作流，也就是常说的 vibe coding。下面是假设的例子，不是客户案例。</p>
<p>一家马来西亚贸易公司，有人搭了一个流程：供应商发票一批准，当天就用 DuitNow 付款。12 月 18 日，一笔 RM15,000 的付款顺利转出。12 月 19 日起，同样一笔付款超过了上限。这时要有人发现，决定拆成几笔还是改走 Interbank GIRO，再通知供应商。搭流程的人如果已经去做别的事，这件事就没有人接。</p>
<p>后量子迁移问的是同一个问题，只是规模更大。微软建议企业先弄清楚自己在哪里用到加密。搭工作流的人如果没有留下记录，公司手上可能就没有这份清单。</p>

<h2>企业级系统，要先定好边界</h2>
<p>我做驻场 AI 工程师（FDE），进企业做工作流时，会先把四件事定下来：</p>
<ol>
<li>权限：工作流只能用这项工作需要的账号和资料。</li>
<li>审批：超过设定金额的付款，或对外发出的信息，要等指定的人确认。</li>
<li>记录：工作流每一次改动都留下记录，看得出是谁改的。</li>
<li>负责人：银行规则或供应商时间表一变，有人去改工作流，再测一次。</li>
</ol>
<p>前三件决定出问题时损失有多大。第四件决定规则变化时，系统能不能继续用。</p>

<h2>规则会变，系统就要跟着改</h2>
<p>银行的上限写明是临时的，之后可能调整或取消。微软和 Google 的迁移时间表，这个月也改了。企业系统面对的就是这种变化。</p>
<p>个人订阅适合自己用、自己负责的事。一旦工作流碰到公司的钱、客户资料或对外承诺，就要有人知道它连着哪些账号，也要有人在规则变的时候去改。</p>
<p>我们在 Hunter Foo Media 做的，是先看你的业务，再建议哪里适合用 AI；落地执行是可选的。我们要做的是：解决企业对 AI 的焦虑，帮你跟上 AI 的脚步。</p>
<p>如果你的工作流碰到付款或客户资料，可以先看我们的<a href="/services/">服务介绍</a>，或直接 WhatsApp 我（+60 19-627 3143）。新加坡的企业如果情况接近，也可以找我聊。每一步都由你确认。我们不保证搜索排名，也不保证会被 AI 工具推荐。费用以书面报价为准。</p>

<h2>核对说明</h2>
<p>后量子联合声明的签署方，以 OpenAI 页面列出的 9 家为准；Google 12 月 3 日的文章列出 8 家，没有 Meta。RM10,000 上限是临时措施，直到另行通知，以银行和 PayNet 之后的公告为准。文中贸易公司的例子是假设，不是客户案例。</p>
""" % (ext(PQC, "Amazon、Anthropic、Apple、Cloudflare、Google、Meta、Microsoft、OpenAI 和 Oracle 发表联合声明"), ext(MSPQC, "微软"), ext(GPQC, "Google"), ext(MYLIMIT, "银行公会和 PayNet"), ext(BNMSEC, "国家银行"))

ART7_EN = """
<p>Two security stories came out in December. Big tech companies signed a statement urging a move to post-quantum cryptography, and Malaysian banks set a temporary RM10,000 per-transaction limit on DuitNow and related transfers. I want to use both to explain how a workflow someone builds alone differs from an enterprise system.</p>

<h2>Two stories, no confirmed link</h2>
<p>On 2 December, %s supporting a move to the US NIST post-quantum cryptography standards as soon as possible. One reason was a theoretical study of lattice-based cryptography that Anthropic published on 30 November. Anthropic and the experts who reviewed the study said the result has no practical effect on systems in use today. On 18 December, %s moved its target for switching critical products and services to hybrid post-quantum cryptography from 2029 to the end of 2027. %s set its target at 2029.</p>
<p>The other story is in Malaysia. From 19 December, %s set a temporary RM10,000 per-transaction limit on DuitNow Transfer, DuitNow QR and instant transfers on the shared ATM network. It applies to retail and business customers until further notice. The stated reason is that the National Security Council raised the national cyber threat level from Moderate to Caution, effective 24 December. %s also issued a statement on the security of the banking system.</p>
<p>No official source currently links the two stories. Neither story means that today's encryption or passwords have been broken.</p>

<h2>A workflow you build yourself works on the day it runs</h2>
<p>Today one person with an AI subscription can build a workflow by talking to the tool, which is often called vibe coding. The example below is hypothetical, not a client case.</p>
<p>At a trading company in Malaysia, someone built a flow that pays each approved supplier invoice by DuitNow on the same day. On 18 December, a RM15,000 payment went through. From 19 December, the same payment is over the limit. Someone has to notice, decide whether to split the payment or switch to Interbank GIRO, and tell the supplier. If the person who built the flow has moved on to other work, nobody picks this up.</p>
<p>The post-quantum migration asks the same question, at a larger scale. Microsoft advises organisations to start by finding out where they use cryptography. If the person who built a workflow left no records, the company may not have that list.</p>

<h2>An enterprise system needs its boundaries set first</h2>
<p>I work as a forward deployed engineer (FDE). When I go into a company to build workflows, I set four things first:</p>
<ol>
<li>Access. The workflow can use only the accounts and data this job needs.</li>
<li>Approval. A payment above a set amount, or a message sent outside the company, waits for a named person to confirm it.</li>
<li>A record. Every change to the workflow is logged, so you can see who changed it.</li>
<li>An owner. When a bank rule or a vendor timeline changes, someone updates the workflow and tests it again.</li>
</ol>
<p>The first three decide how much a problem costs when it happens. The fourth decides whether the system keeps working after the rules change.</p>

<h2>Rules change, so the system has to change with them</h2>
<p>The bank limit is stated as temporary, and it may be adjusted or lifted later. Microsoft and Google also changed their migration timelines this month. This is the kind of change a business system faces.</p>
<p>A personal subscription suits work you use yourself and are responsible for yourself. Once a workflow touches the company's money, customer data or promises to other parties, someone has to know which accounts it connects to, and someone has to update it when the rules change.</p>
<p>At Hunter Foo Media, we look at your business first, then suggest where AI fits. Implementation is optional. Our job is to ease businesses' anxiety about AI and help you keep pace with AI.</p>
<p>If your workflows touch payments or customer data, you can start with <a href="/services/">what we offer</a>, or WhatsApp me at +60 19-627 3143. If you are in Singapore and the situation is close, you can also talk to me. You approve each step. We do not promise search rankings or recommendations from AI tools. Fees are by written quote.</p>

<h2>Source notes</h2>
<p>The signatories of the post-quantum joint statement follow the 9 companies listed on OpenAI's page. Google's 3 December article lists 8, without Meta. The RM10,000 limit is a temporary measure until further notice, and later notices from the banks and PayNet take precedence. The trading company example is hypothetical, not a client case.</p>
""" % (ext(PQC, "Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI and Oracle published a joint statement"), ext(MSPQC, "Microsoft"), ext(GPQC, "Google"), ext(MYLIMIT, "the banking associations and PayNet"), ext(BNMSEC, "Bank Negara Malaysia"))

ART7_MS = """
<p>Dua berita keselamatan keluar pada bulan Disember. Syarikat teknologi besar menandatangani kenyataan yang menggesa peralihan kepada kriptografi pascakuantum, dan bank di Malaysia menetapkan had sementara RM10,000 setiap transaksi untuk DuitNow dan pemindahan berkaitan. Saya mahu guna kedua-duanya untuk terangkan beza antara aliran kerja yang dibina sendiri dengan sistem perusahaan.</p>

<h2>Dua berita, tiada kaitan yang disahkan</h2>
<p>Pada 2 Disember, %s yang menyokong peralihan secepat mungkin kepada piawaian kriptografi pascakuantum NIST di Amerika Syarikat. Salah satu sebabnya ialah kajian teori tentang kriptografi berasaskan kekisi yang diterbitkan oleh Anthropic pada 30 November. Anthropic dan pakar yang menyemak kajian itu menyatakan bahawa hasil ini tiada kesan praktikal pada sistem yang digunakan hari ini. Pada 18 Disember, %s memajukan sasaran untuk memindahkan produk dan perkhidmatan kritikal kepada kriptografi pascakuantum hibrid, daripada 2029 kepada akhir 2027. Sasaran %s ialah 2029.</p>
<p>Satu lagi berita berlaku di Malaysia. Mulai 19 Disember, %s menetapkan had sementara RM10,000 setiap transaksi untuk DuitNow Transfer, DuitNow QR dan pemindahan segera melalui rangkaian ATM kongsi. Had ini terpakai kepada pelanggan individu dan perniagaan sehingga dimaklumkan kelak. Sebab yang dinyatakan ialah Majlis Keselamatan Negara menaikkan tahap ancaman siber negara daripada Sederhana kepada Berjaga-jaga, berkuat kuasa 24 Disember. %s juga mengeluarkan kenyataan tentang keselamatan sistem perbankan.</p>
<p>Setakat ini tiada sumber rasmi yang mengaitkan kedua-dua berita ini. Kedua-duanya juga tidak bermaksud penyulitan atau kata laluan hari ini sudah dipecahkan.</p>

<h2>Aliran kerja yang dibina sendiri berfungsi pada hari ia berjalan</h2>
<p>Sekarang seseorang yang melanggan satu alat AI boleh membina aliran kerja melalui perbualan dengan alat itu, cara yang sering dipanggil vibe coding. Contoh di bawah ialah andaian, bukan kes pelanggan.</p>
<p>Di sebuah syarikat perdagangan di Malaysia, seseorang membina satu aliran yang membayar setiap invois pembekal yang diluluskan melalui DuitNow pada hari yang sama. Pada 18 Disember, bayaran RM15,000 berjaya dihantar. Mulai 19 Disember, bayaran yang sama melebihi had. Seseorang perlu menyedarinya, memutuskan sama ada mahu pecahkan bayaran itu atau tukar kepada Interbank GIRO, kemudian maklumkan pembekal. Jika orang yang membina aliran itu sudah beralih kepada kerja lain, tiada sesiapa yang mengambil alih perkara ini.</p>
<p>Peralihan pascakuantum bertanya soalan yang sama, pada skala yang lebih besar. Microsoft menasihatkan organisasi supaya mula-mula mengetahui di mana mereka menggunakan kriptografi. Jika orang yang membina aliran kerja tidak meninggalkan rekod, syarikat mungkin tidak mempunyai senarai itu.</p>

<h2>Sistem perusahaan perlu tetapkan sempadan dahulu</h2>
<p>Saya bekerja sebagai jurutera AI yang ditempatkan dalam syarikat (FDE). Apabila saya masuk ke syarikat untuk membina aliran kerja, saya tetapkan empat perkara dahulu:</p>
<ol>
<li>Akses. Aliran kerja hanya boleh menggunakan akaun dan data yang diperlukan untuk kerja ini.</li>
<li>Kelulusan. Bayaran melebihi jumlah yang ditetapkan, atau mesej yang dihantar keluar, menunggu pengesahan daripada orang yang dinamakan.</li>
<li>Rekod. Setiap perubahan pada aliran kerja direkodkan, supaya nampak siapa yang mengubahnya.</li>
<li>Penjaga. Apabila peraturan bank atau jadual masa pembekal berubah, ada orang yang mengemas kini aliran kerja dan mengujinya semula.</li>
</ol>
<p>Tiga perkara pertama menentukan betapa besar kerugian apabila berlaku masalah. Perkara keempat menentukan sama ada sistem masih boleh digunakan selepas peraturan berubah.</p>

<h2>Peraturan berubah, jadi sistem perlu berubah bersamanya</h2>
<p>Had bank itu dinyatakan sebagai sementara, dan mungkin diselaraskan atau dibatalkan kemudian. Microsoft dan Google juga mengubah jadual masa peralihan mereka bulan ini. Sistem perniagaan berdepan dengan perubahan seperti ini.</p>
<p>Langganan peribadi sesuai untuk kerja yang anda guna sendiri dan anda tanggung sendiri. Apabila aliran kerja menyentuh wang syarikat, data pelanggan atau janji kepada pihak lain, seseorang perlu tahu akaun mana yang disambungkan kepadanya, dan seseorang perlu mengubahnya apabila peraturan berubah.</p>
<p>Di Hunter Foo Media, kami melihat perniagaan anda dahulu, kemudian mencadangkan di mana AI sesuai. Pelaksanaan adalah pilihan. Kerja kami ialah mengurangkan kebimbangan perniagaan terhadap AI dan membantu anda kekal seiring dengan AI.</p>
<p>Jika aliran kerja anda menyentuh bayaran atau data pelanggan, anda boleh mula dengan <a href="/services/">apa yang kami tawarkan</a>, atau WhatsApp saya di +60 19-627 3143. Jika anda di Singapura dan keadaannya dekat, anda juga boleh berbincang dengan saya. Anda luluskan setiap langkah. Kami tidak menjanjikan kedudukan carian atau cadangan daripada alat AI. Yuran melalui sebut harga bertulis.</p>

<h2>Nota sumber</h2>
<p>Penandatangan kenyataan bersama pascakuantum mengikut 9 syarikat yang disenaraikan di halaman OpenAI. Artikel Google pada 3 Disember menyenaraikan 8 syarikat, tanpa Meta. Had RM10,000 ialah langkah sementara sehingga dimaklumkan kelak, dan notis kemudian daripada bank serta PayNet menjadi rujukan. Contoh syarikat perdagangan ialah andaian, bukan kes pelanggan.</p>
""" % (ext(PQC, "Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI dan Oracle mengeluarkan kenyataan bersama"), ext(MSPQC, "Microsoft"), ext(GPQC, "Google"), ext(MYLIMIT, "persatuan bank dan PayNet"), ext(BNMSEC, "Bank Negara Malaysia"))

ART7 = {"slug": "enterprise-fde-security-vs-vibe-coding", "date": "2026-12-21",
  "en": {"title": "Anyone Can Build a Workflow. A Business System Also Needs an Owner | Hunter Foo Media",
         "h1": "Anyone can build a workflow. A business system also needs an owner",
         "desc": "Big tech urged a post-quantum cryptography migration, and Malaysian banks capped DuitNow transfers at RM10,000 per transaction. Why a vibe-coded workflow differs from an enterprise system with an owner.",
         "lede": "Two security stories came out in December. Big tech companies signed a statement urging a move to post-quantum cryptography, and Malaysian banks set a temporary RM10,000 per-transaction limit on DuitNow and related transfers. I want to use both to explain how a workflow someone builds alone differs from an enterprise system.",
         "eyebrow": "AI · BUSINESS SECURITY", "body": ART7_EN, "next": "NEXT STEP", "cta": "Want to know who looks after your workflows?",
         "wa": "Hi Hunter, I read your note on workflows and business systems. Our business is: ____", "cta_note": "Malaysian number +60196273143. English or Chinese. Fees by written quote."},
  "zh": {"title": "工作流自己搭得出来，企业系统还要有人守｜Hunter Foo Media",
         "h1": "工作流自己搭得出来，企业系统还要有人守",
         "desc": "科技巨头联署催促迁移后量子密码，马来西亚银行给 DuitNow 设了每笔 RM10,000 临时上限。个人 vibe coding 跑通一次不难，企业系统要有安全边界，规则变了还要有人改。",
         "lede": "12 月有两件安全相关的事：科技巨头联署催促迁移后量子密码，马来西亚银行给 DuitNow 等设了每笔 RM10,000 的临时上限。我想借这两件事，讲清楚个人自己搭的工作流，和企业级系统差在哪里。",
         "eyebrow": "AI · 企业安全", "body": ART7_ZH, "next": "下一步", "cta": "想知道公司的工作流谁在守？",
         "wa": "你好 Hunter，我看了你写的「工作流自己搭得出来，企业系统还要有人守」。我们的业务是：＿＿", "cta_note": "马来西亚号码 +60196273143。简体中文或英文都行。费用以书面报价为准。"},
  "ms": {"title": "Sesiapa Boleh Bina Aliran Kerja. Sistem Perniagaan Juga Perlukan Penjaga | Hunter Foo Media",
         "h1": "Sesiapa boleh bina aliran kerja. Sistem perniagaan juga perlukan penjaga",
         "desc": "Syarikat teknologi besar menggesa peralihan kriptografi pascakuantum, dan bank di Malaysia mengehadkan DuitNow kepada RM10,000 setiap transaksi. Bezanya aliran kerja vibe coding dengan sistem perusahaan yang ada penjaga.",
         "lede": "Dua berita keselamatan keluar pada bulan Disember. Syarikat teknologi besar menandatangani kenyataan yang menggesa peralihan kepada kriptografi pascakuantum, dan bank di Malaysia menetapkan had sementara RM10,000 setiap transaksi untuk DuitNow dan pemindahan berkaitan. Saya mahu guna kedua-duanya untuk terangkan beza antara aliran kerja yang dibina sendiri dengan sistem perusahaan.",
         "eyebrow": "AI · KESELAMATAN PERNIAGAAN", "body": ART7_MS, "next": "LANGKAH SETERUSNYA", "cta": "Nak tahu siapa jaga aliran kerja syarikat anda?",
         "wa": "Hai Hunter, saya baca catatan anda tentang aliran kerja dan sistem perniagaan. Perniagaan kami: ____", "cta_note": "Nombor Malaysia +60196273143. Bahasa Inggeris atau Cina. Yuran melalui sebut harga bertulis."}}

ZAP = "https://x.com/zapier/status/2133625789937541547"
WA1 = "https://x.com/sohel023010/status/2132051085955330081"
WA2 = "https://x.com/PeterFlyskylz/status/2132133442296975529"
MOTH = "https://x.com/i/status/2132404837161820336"
MOTHREPLY = "https://x.com/i/status/2132413328123437284"
VIDS1 = "https://x.com/GoogleWorkspace/status/2132883937605173315"
VIDS2 = "https://x.com/GoogleWorkspace/status/2133634586261262414"
OES = "https://x.com/OpenAI/status/2132901997800239446"
MEET25 = "https://x.com/GoogleWorkspace/status/2132524771057307714"

ART8_ZH = """
<p>很多马来西亚企业老板最近都在试 AI 自动化。以前搭一条自动流程要找工程师写代码，现在打开工具说一句话就能跑起来。</p>
<p>但速度变快之后，新的问题出现了。软件没有弹窗报错，员工以为系统在正常干活，结果钱和客户已经在后台悄悄漏掉。</p>
<p>过去一周，有三件发生在行业和本地的真实变动，刚好照出了新马企业用 AI 时最容易踩的三个坑。</p>

<h2>一、后台最贵的坑，是 AI 没报错却已经干错</h2>
<p>12 月 17 日，Zapier Research 公布了一项实测结果。他们让 AI 搭了 60 条工作流，上线后刻意模拟公司日常一定会发生的小改动，比如把电子表格里的分页改个名字，或者把同一份任务发两次（来源：%s）。</p>
<p>结果很直接。有一条 Agent 流程被 Slack 拦截后，连续三天跑了约 70 次，每次都汇报「Task completed」（来源：%s）。多数流程收到同一份任务两次时，直接执行了两次，而且没有人收到提醒。就算在提示词里写上「出错请通知我并尽量修复」，结果也没有明显改善。</p>
<p>对马来西亚企业来说，这种事每天都在发生。行政同事顺手把 Google Sheets 的「12月订单」改名成「12月订单_最终版」，或者客户在 WhatsApp 连发两次同样的下单信息。如果流程没有防呆设计，系统可能漏单三天，也可能重复发货两次，表面上却一片绿灯。</p>
<p><strong>老板可以直接做的动作：</strong></p>
<ol>
<li>新流程上线后的第一周，不要只看后台的「已完成」状态。每天固定抽查 5 笔真实输出，核对表格、发票或客服记录有没有漏掉或重复。</li>
<li>凡是涉及发消息、建订单、扣库存的流程，必须先加上去重规则，比如用订单编号或客户电话加日期做唯一标记。</li>
<li>不要靠提示词让 AI 自己报错。把失败提醒设在流程节点本身，只要接口返回失败或数据为空，立刻把告警发到负责人的邮箱或工作群。</li>
</ol>

<h2>二、把客户入口全绑在一个平台上，规则一变就会断线</h2>
<p>大马和新加坡的本地生意，很多都靠 WhatsApp 接单、发报价、跟进售后。但在 12 月 14 日前后，X 上多位行业人士转述，Meta 开始在多数市场执行条款，禁止通用型 AI 助理接入 WhatsApp Business API，只有欧洲、巴西和土耳其因监管原因暂作例外（来源：%s，详见文末核实说明）。</p>
<p>这不代表所有商家用的 WhatsApp 客服工具都被一刀切禁止。但它提醒了每一家依赖即时通讯做生意的企业一件事：平台可以随时重新定义「什么工具算合规」。一旦你的客户名单、跟进记录和自动回复全绑在单一平台的规则里，对方改一行条款，你的前端接待就会立刻停摆。</p>
<p><strong>老板可以直接做的动作：</strong></p>
<ol>
<li>本周盘点一次公司的客户资料。如果把某个聊天软件关掉，你的团队还能不能在 10 分钟内调出过去三个月的客户名单、报价记录和跟进状态。</li>
<li>把聊天工具当成接待入口，而不是资料库。客户每次询价、下单或投诉，都应该把核心字段同步回公司自己的表格或 CRM 里。</li>
</ol>

<h2>三、前台省了小钱，却让客户失去信任</h2>
<p>另一件事发生在新加坡淡滨尼夜市。12 月 14 日，本地媒体 Mothership 报道，有夜市摊主为了控制预算，直接用 AI 生成食物菜单图，省下了请设计师的费用（来源：%s）。</p>
<p>但帖子下面很快出现本地消费者的反感留言。有新加坡网友直言，宁愿看手机拍的普通实拍图，也不想看到让人倒胃口的 AI 生成食物图，每次看到都会直接走开（来源：%s）。</p>
<p>这个例子对新马中小企业非常实用。现在做图、做视频的门槛越来越低，比如 Google Vids 在 1 月 31 日前把每月 AI 视频生成额度从 4 条提高到 25 条，也支持把 Docs、PDF 或 Word 文件直接转成视频（来源：%s）。工具确实省时间，但如果用在面向客户的真实产品展示上，客户一眼看出「这是假的」，省下的设计费远远补不回流失的成交。</p>
<p><strong>老板可以直接做的动作：</strong></p>
<ol>
<li>把公司里的 AI 用途切成两块：对内提速，对外保真。</li>
<li>对内可以放心交给 AI 处理，比如用 Google Meet 的多语言会议记录整理华语或英语会议纪要，用文档转视频做内部培训草稿，或者让团队起草邮件初稿。</li>
<li>对外展示产品、门店、团队和交付成果时，坚持用真实照片和真实案例。AI 只负责排版、润色文字和整理结构，不替你捏造画面。</li>
</ol>

<h2>写在最后</h2>
<p>OpenAI 在 12 月 15 日发布的 Enterprise Signals 报告里提到一个数字：领先企业的团队定期使用 AI 代理操作浏览器或电脑的比例，是一般企业的 7 倍（来源：%s）。</p>
<p>差距已经不在谁先买了订阅，而在谁把 AI 放进了真实业务流程，并且定好了验收标准。先查清后台会不会静默出错，再把客户数据留在自己手里，最后守住前台的真实感。把这三件事做扎实，工具怎么更新，公司都能稳稳接住。</p>
<p>Hunter Foo Media 的工作很简单：解决企业对 AI 的焦虑，帮你跟上 AI 的脚步。</p>

<h2>地区可用性与核实说明</h2>
<p>本文引用的 Zapier 60 条工作流实测（2026-12-17）、OpenAI Enterprise Signals 报告 7 倍比例（2026-12-15）、Mothership 淡滨尼夜市报道及网友回复（2026-12-14）、Google Vids 额度与文档转视频更新（2026-12-15、2026-12-17）均核对自对应官方或原帖 X 内容。WhatsApp Business API 限制通用型 AI 助理一事来自 X 平台第三方账号（%s、%s，2026-12-13）转述，本轮未检索到 Meta 官方原帖，具体适用范围以 Meta 官方政策为准。Google Meet 会议记录与逐字稿新增至 25 种语言（2026-12-14，%s明确列出华语、泰语、越南语等，未列出马来语）；Google Vids 活动与功能更新的新马地区具体可用性与账号资格，官方原帖未逐一列明，使用前请以各企业后台实际显示为准。</p>
""" % (ext(ZAP, "Zapier 官方 X 帖"), ext(ZAP, "Zapier 官方 X 帖"), ext(WA1, "第三方 X 帖子转述"), ext(MOTH, "Mothership 官方 X 帖"), ext(MOTHREPLY, "X 网友公开回复"), ext(VIDS1, "Google Workspace 官方 X 帖"), ext(OES, "OpenAI 官方 X 帖"), ext(WA1, "@sohel023010"), ext(WA2, "@PeterFlyskylz"), ext(MEET25, "官方帖"))

ART8_EN = """
<p>Many business owners in Malaysia have started trying AI automation. Building an automated workflow used to mean hiring an engineer to write code. Now you open a tool, say one sentence, and the workflow runs.</p>
<p>The speed brings a new problem. The software shows no error message. Staff assume the system is doing its job. Meanwhile, money and customers have quietly slipped away in the background.</p>
<p>Three real changes from the past week, in the industry and in local news, show three problems that businesses in Singapore and Malaysia run into most often when they use AI.</p>

<h2>1. The expensive back-office problem is AI getting it wrong without raising an error</h2>
<p>On 17 December, Zapier Research published the results of a test. It had AI build 60 workflows. After launch, it deliberately simulated small changes that happen in everyday company work, such as renaming a tab in a spreadsheet or sending the same task twice (source: %s).</p>
<p>The results were clear. One agent workflow was blocked by Slack, then ran about 70 times over three days and reported "Task completed" each time (source: %s). Most workflows that received the same task twice carried it out twice, and nobody was alerted. Adding "tell me if something goes wrong and try to fix it" to the prompt made no clear difference.</p>
<p>For businesses in Malaysia, this kind of thing happens every day. An admin colleague renames the Google Sheets tab "December orders" to "December orders_final", or a customer sends the same order message twice on WhatsApp. If the workflow has no safeguard against this, the system might miss orders for three days, or ship an order twice, while everything looks fine on the surface.</p>
<p><strong>What an owner can do now:</strong></p>
<ol>
<li>In the first week after a new workflow goes live, do not rely on the "completed" status. Check 5 real outputs every day, and look for missing or duplicate entries in the spreadsheet, invoices or customer service records.</li>
<li>Any workflow that sends messages, creates orders or deducts stock needs a rule against duplicates first. For example, use the order number, or the customer's phone number plus the date, as a unique marker.</li>
<li>Do not rely on the prompt to make AI report its own errors. Set the failure alert on the workflow step itself. If a connection returns a failure or the data is empty, send an alert straight away to the person responsible, by email or in the work group chat.</li>
</ol>

<h2>2. If every customer entry point sits on one platform, a rule change can cut you off</h2>
<p>Many local businesses in Singapore and Malaysia use WhatsApp to take orders, send quotes and follow up after a sale. Around 14 December, several industry accounts on X reported that Meta had started enforcing terms in most markets that ban general-purpose AI assistants from the WhatsApp Business API. Europe, Brazil and Turkey were left out for now because of regulation (source: %s; see the source notes at the end).</p>
<p>This does not mean every WhatsApp customer service tool used by businesses is banned. It reminds every business that sells through messaging apps of one thing. A platform can redefine which tools count as compliant at any time. If your customer list, follow-up records and automatic replies all depend on one platform's rules, a single changed line in its terms can stop your customer replies at once.</p>
<p><strong>What an owner can do now:</strong></p>
<ol>
<li>Check your company's customer records this week. If you switched off one chat app, could your team still find the last three months of customer lists, quote records and follow-up status within 10 minutes?</li>
<li>Treat the chat tool as the front door where customers reach you, and keep your records elsewhere. Each time a customer asks for a quote, places an order or complains, copy the key fields back into your company's own spreadsheet or CRM.</li>
</ol>

<h2>3. Saving a little money on customer-facing material can cost you trust</h2>
<p>Another story came from the Tampines pasar malam in Singapore. On 14 December, local outlet Mothership reported that some stall owners had used AI-generated food images for their menus to keep costs down, saving the fee for a designer (source: %s).</p>
<p>Local customers soon pushed back in the replies. One person in Singapore said they would rather see an ordinary photo taken on a phone than an AI-generated food image that puts them off their food, and that they walk away whenever they see one (source: %s).</p>
<p>This example matters for SMEs in Singapore and Malaysia. Making images and videos keeps getting easier. For example, Google Vids raised the monthly AI video generation limit from 4 to 25 until 31 January, and it can turn Docs, PDF or Word files straight into video (source: %s). The tools do save time. If you use them to show customers your real products, and customers can tell at a glance that the image is fake, the design fee you saved will not make up for the lost sales.</p>
<p><strong>What an owner can do now:</strong></p>
<ol>
<li>Split how your company uses AI into two groups: internal work, where speed matters, and customer-facing material, where it has to be real.</li>
<li>Internal work can go to AI. For example, use Google Meet's multilingual meeting notes to write up meetings held in Mandarin or English, turn documents into video for internal training drafts, or have the team draft emails.</li>
<li>When you show customers your products, shop, team or finished work, stick to real photos and real examples. Let AI handle layout, polish wording and organise structure. Do not let it make up the picture.</li>
</ol>

<h2>In closing</h2>
<p>OpenAI's Enterprise Signals report, published on 15 December, gives one figure. Teams at leading companies are 7 times as likely as teams at typical companies to regularly use AI agents to operate a browser or a computer (source: %s).</p>
<p>The gap no longer comes from who bought a subscription first. It comes from who put AI into real business processes and set clear checks for the results. First, find out whether the back office fails without telling anyone. Then keep customer data in your own hands. Then keep customer-facing material real. If you get these three right, your company can handle whatever the tools change next.</p>
<p>Hunter Foo Media's work is simple: we remove the anxiety businesses have about AI and help you keep up with AI.</p>

<h2>Regional availability and source notes</h2>
<p>The Zapier test of 60 workflows (17 December 2026), the 7x figure in OpenAI's Enterprise Signals report (15 December 2026), the Mothership report on the Tampines pasar malam and the reader's reply (14 December 2026), and the Google Vids limit and document-to-video updates (15 and 17 December 2026) were checked against the matching official or original posts on X. The report that the WhatsApp Business API restricts general-purpose AI assistants comes from third-party accounts on X (%s and %s, 13 December 2026). We did not find Meta's own post on this, so Meta's official policy decides the exact scope. Google Meet meeting notes and transcripts were extended to 25 languages (14 December 2026); %s lists Mandarin, Thai, Vietnamese and others, and does not list Malay. The official posts do not say which Google Vids offer and feature update are available in Singapore and Malaysia, or which accounts qualify. Check what your business account shows before you use them.</p>
""" % (ext(ZAP, "Zapier's official X post"), ext(ZAP, "Zapier's official X post"), ext(WA1, "third-party posts on X"), ext(MOTH, "Mothership's official X post"), ext(MOTHREPLY, "a public reply on X"), ext(VIDS1, "Google Workspace's official X post"), ext(OES, "OpenAI's official X post"), ext(WA1, "@sohel023010"), ext(WA2, "@PeterFlyskylz"), ext(MEET25, "the official post"))

ART8_MS = """
<p>Kebelakangan ini, ramai pemilik perniagaan di Malaysia mula mencuba automasi AI. Dahulu, untuk membina satu aliran kerja automatik, syarikat perlu mencari jurutera untuk menulis kod. Sekarang, anda buka alat, sebut satu ayat, dan aliran kerja itu berjalan.</p>
<p>Apabila kerja menjadi lebih pantas, masalah baharu muncul. Perisian tidak memaparkan sebarang mesej ralat. Pekerja menyangka sistem sedang menjalankan tugasnya. Sedangkan wang dan pelanggan sudah terlepas secara senyap di belakang tabir.</p>
<p>Tiga perubahan sebenar minggu lepas, dalam industri dan dalam berita tempatan, menunjukkan tiga masalah yang paling kerap dihadapi oleh perniagaan di Singapura dan Malaysia apabila mereka menggunakan AI.</p>

<h2>1. Masalah paling mahal di belakang tabir ialah AI tersilap tanpa memaparkan ralat</h2>
<p>Pada 17 Disember, Zapier Research menerbitkan hasil satu ujian. Mereka menyuruh AI membina 60 aliran kerja. Selepas aliran kerja dilancarkan, mereka sengaja mensimulasikan perubahan kecil yang pasti berlaku dalam kerja harian syarikat, seperti menukar nama tab dalam hamparan, atau menghantar tugasan yang sama dua kali (sumber: %s).</p>
<p>Hasilnya jelas. Satu aliran kerja ejen disekat oleh Slack, kemudian berjalan kira-kira 70 kali dalam masa tiga hari dan melaporkan "Task completed" setiap kali (sumber: %s). Kebanyakan aliran kerja yang menerima tugasan yang sama dua kali terus melaksanakannya dua kali, dan tiada sesiapa dimaklumkan. Menambah "beritahu saya jika ada masalah dan cuba betulkan" dalam arahan juga tidak membawa perbezaan yang jelas.</p>
<p>Bagi perniagaan di Malaysia, perkara seperti ini berlaku setiap hari. Rakan sekerja di bahagian pentadbiran menukar nama tab Google Sheets "Pesanan Disember" kepada "Pesanan Disember_akhir", atau pelanggan menghantar mesej pesanan yang sama dua kali di WhatsApp. Jika aliran kerja tiada perlindungan terhadap perkara ini, sistem mungkin terlepas pesanan selama tiga hari, atau menghantar pesanan dua kali, sedangkan pada permukaan semuanya kelihatan baik.</p>
<p><strong>Apa yang pemilik boleh buat sekarang:</strong></p>
<ol>
<li>Pada minggu pertama selepas aliran kerja baharu dilancarkan, jangan bergantung pada status "selesai". Semak 5 output sebenar setiap hari, dan lihat sama ada ada rekod yang tertinggal atau berulang dalam hamparan, invois atau rekod khidmat pelanggan.</li>
<li>Setiap aliran kerja yang menghantar mesej, mencipta pesanan atau menolak stok perlu ada peraturan untuk mengelak pendua terlebih dahulu. Contohnya, gunakan nombor pesanan, atau nombor telefon pelanggan bersama tarikh, sebagai penanda unik.</li>
<li>Jangan bergantung pada arahan untuk membuat AI melaporkan ralatnya sendiri. Tetapkan amaran kegagalan pada langkah aliran kerja itu sendiri. Jika sambungan memulangkan kegagalan atau data kosong, hantar amaran serta-merta kepada orang yang bertanggungjawab, melalui e-mel atau kumpulan kerja.</li>
</ol>

<h2>2. Jika semua pintu masuk pelanggan terikat pada satu platform, perubahan peraturan boleh memutuskan hubungan anda</h2>
<p>Banyak perniagaan tempatan di Singapura dan Malaysia menggunakan WhatsApp untuk menerima pesanan, menghantar sebut harga dan membuat susulan selepas jualan. Sekitar 14 Disember, beberapa akaun industri di X melaporkan bahawa Meta mula menguatkuasakan terma di kebanyakan pasaran yang melarang pembantu AI tujuan umum daripada menggunakan WhatsApp Business API. Eropah, Brazil dan Turki dikecualikan buat sementara waktu atas sebab peraturan (sumber: %s; lihat nota sumber di hujung).</p>
<p>Ini tidak bermaksud semua alat khidmat pelanggan WhatsApp yang digunakan oleh peniaga diharamkan. Ia mengingatkan setiap perniagaan yang berniaga melalui aplikasi pemesejan tentang satu perkara. Platform boleh mentakrifkan semula alat mana yang dikira patuh pada bila-bila masa. Jika senarai pelanggan, rekod susulan dan balasan automatik anda semuanya bergantung pada peraturan satu platform, satu baris terma yang diubah boleh memberhentikan balasan kepada pelanggan anda serta-merta.</p>
<p><strong>Apa yang pemilik boleh buat sekarang:</strong></p>
<ol>
<li>Semak rekod pelanggan syarikat anda minggu ini. Jika satu aplikasi sembang ditutup, bolehkah pasukan anda masih mencari senarai pelanggan, rekod sebut harga dan status susulan untuk tiga bulan lepas dalam masa 10 minit?</li>
<li>Anggap alat sembang sebagai pintu masuk, bukan tempat menyimpan rekod. Setiap kali pelanggan bertanya harga, membuat pesanan atau membuat aduan, salin medan utama kembali ke hamparan atau CRM syarikat anda sendiri.</li>
</ol>

<h2>3. Menjimatkan sedikit wang pada bahan untuk pelanggan boleh menghilangkan kepercayaan mereka</h2>
<p>Satu lagi cerita datang dari pasar malam Tampines di Singapura. Pada 14 Disember, media tempatan Mothership melaporkan bahawa ada peniaga gerai menggunakan gambar makanan janaan AI untuk menu mereka bagi mengawal kos, sekali gus menjimatkan bayaran pereka (sumber: %s).</p>
<p>Pelanggan tempatan tidak lama kemudian membantah dalam ruangan balasan. Seorang di Singapura berkata dia lebih rela melihat gambar biasa yang diambil dengan telefon daripada gambar makanan janaan AI yang membuatkan dia hilang selera, dan dia terus beredar setiap kali melihatnya (sumber: %s).</p>
<p>Contoh ini penting untuk PKS di Singapura dan Malaysia. Membuat gambar dan video semakin mudah. Contohnya, Google Vids menaikkan had penjanaan video AI bulanan daripada 4 kepada 25 sehingga 31 Januari, dan boleh menukar fail Docs, PDF atau Word terus kepada video (sumber: %s). Alat ini memang menjimatkan masa. Jika anda menggunakannya untuk menunjukkan produk sebenar kepada pelanggan, dan pelanggan terus nampak bahawa gambar itu palsu, bayaran pereka yang dijimatkan tidak dapat menggantikan jualan yang hilang.</p>
<p><strong>Apa yang pemilik boleh buat sekarang:</strong></p>
<ol>
<li>Bahagikan penggunaan AI dalam syarikat anda kepada dua kumpulan: kerja dalaman, yang mementingkan kelajuan, dan bahan untuk pelanggan, yang mesti sebenar.</li>
<li>Kerja dalaman boleh diserahkan kepada AI. Contohnya, gunakan nota mesyuarat pelbagai bahasa Google Meet untuk menyusun minit mesyuarat dalam bahasa Mandarin atau Inggeris, tukar dokumen kepada video untuk draf latihan dalaman, atau biarkan pasukan menyediakan draf e-mel.</li>
<li>Apabila menunjukkan produk, kedai, pasukan atau hasil kerja kepada pelanggan, gunakan gambar sebenar dan contoh sebenar. Biarkan AI mengurus susun atur, mengemas ayat dan menyusun struktur. Jangan biarkan AI mereka gambar.</li>
</ol>

<h2>Penutup</h2>
<p>Laporan Enterprise Signals oleh OpenAI, yang diterbitkan pada 15 Disember, memberikan satu angka. Pasukan di syarikat terkemuka 7 kali lebih berkemungkinan berbanding pasukan di syarikat biasa untuk kerap menggunakan ejen AI bagi mengendalikan pelayar atau komputer (sumber: %s).</p>
<p>Jurang itu tidak lagi berpunca daripada siapa yang membeli langganan dahulu. Ia berpunca daripada siapa yang memasukkan AI ke dalam proses perniagaan sebenar dan menetapkan semakan yang jelas untuk hasilnya. Mula-mula, ketahui sama ada kerja di belakang tabir gagal tanpa sesiapa dimaklumkan. Kemudian, simpan data pelanggan di tangan anda sendiri. Kemudian, pastikan bahan untuk pelanggan kekal sebenar. Jika tiga perkara ini dibuat dengan betul, syarikat anda boleh menghadapi apa sahaja perubahan pada alat.</p>
<p>Kerja Hunter Foo Media mudah: kami mengurangkan kebimbangan perniagaan terhadap AI dan membantu anda kekal seiring dengan AI.</p>

<h2>Ketersediaan serantau dan nota sumber</h2>
<p>Ujian Zapier terhadap 60 aliran kerja (17 Disember 2026), angka 7 kali dalam laporan Enterprise Signals OpenAI (15 Disember 2026), laporan Mothership tentang pasar malam Tampines dan balasan pembaca (14 Disember 2026), serta kemas kini had dan penukaran dokumen kepada video Google Vids (15 dan 17 Disember 2026) disemak berdasarkan hantaran X rasmi atau asal yang berkaitan. Laporan bahawa WhatsApp Business API mengehadkan pembantu AI tujuan umum datang daripada akaun pihak ketiga di X (%s dan %s, 13 Disember 2026). Kami tidak menemui hantaran Meta sendiri tentang perkara ini, jadi skop sebenar bergantung pada dasar rasmi Meta. Nota mesyuarat dan transkrip Google Meet diperluas kepada 25 bahasa (14 Disember 2026); %s menyenaraikan bahasa Mandarin, Thai, Vietnam dan lain-lain, tetapi tidak menyenaraikan bahasa Melayu. Hantaran rasmi tidak menyatakan tawaran dan kemas kini ciri Google Vids tersedia di Singapura dan Malaysia atau tidak, atau akaun mana yang layak. Semak paparan dalam akaun perniagaan anda sebelum menggunakannya.</p>
""" % (ext(ZAP, "hantaran X rasmi Zapier"), ext(ZAP, "hantaran X rasmi Zapier"), ext(WA1, "hantaran X pihak ketiga"), ext(MOTH, "hantaran X rasmi Mothership"), ext(MOTHREPLY, "balasan awam di X"), ext(VIDS1, "hantaran X rasmi Google Workspace"), ext(OES, "hantaran X rasmi OpenAI"), ext(WA1, "@sohel023010"), ext(WA2, "@PeterFlyskylz"), ext(MEET25, "hantaran rasmi"))

ART8 = {"slug": "when-ai-says-done-three-checks-for-smes", "date": "2026-12-22",
  "en": {"title": "When AI Says \"Done\", Did Your Business Actually Run? | Hunter Foo Media",
         "h1": "When AI says \"done\", did your business actually run?",
         "desc": "Zapier tested 60 AI workflows and found that small everyday changes make them fail without an alert. With a reported WhatsApp API rule change and AI menus at a Singapore night market, here are 3 checks for SMEs.",
         "lede": "An AI workflow can report \"Task completed\" while orders go missing or get processed twice. Three checks for businesses in Singapore and Malaysia, based on last week's changes.",
         "eyebrow": "AI · WORKFLOW CHECKS", "body": ART8_EN, "next": "NEXT STEP", "cta": "Want to check whether your AI workflows really run?",
         "wa": "Hi Hunter, I read your note on AI workflows reporting done. Our business is: ____", "cta_note": "Malaysian number +60196273143. English or Chinese. Fees by written quote."},
  "zh": {"title": "AI 汇报「已完成」，你的业务真的跑通了吗？｜Hunter Foo Media",
         "h1": "AI 汇报「已完成」，你的业务真的跑通了吗？",
         "desc": "Zapier 实测 60 条 AI 工作流后发现，日常小改动会让流程静默出错。结合 WhatsApp API 规则变动与新加坡夜市 AI 菜单案例，给新马企业 3 项直接可用的上线检查。",
         "lede": "很多马来西亚企业老板最近都在试 AI 自动化。以前搭一条自动流程要找工程师写代码，现在打开工具说一句话就能跑起来。",
         "eyebrow": "AI · 流程检查", "body": ART8_ZH, "next": "下一步", "cta": "想检查公司的 AI 流程是否真的跑通？",
         "wa": "你好 Hunter，我看了你写的「AI 汇报已完成，你的业务真的跑通了吗」。我们的业务是：＿＿", "cta_note": "马来西亚号码 +60196273143。简体中文或英文都行。费用以书面报价为准。"},
  "ms": {"title": "Apabila AI Melaporkan \"Selesai\", Adakah Perniagaan Anda Benar-benar Berjalan? | Hunter Foo Media",
         "h1": "Apabila AI melaporkan \"selesai\", adakah perniagaan anda benar-benar berjalan?",
         "desc": "Zapier menguji 60 aliran kerja AI dan mendapati perubahan kecil harian membuatnya gagal tanpa amaran. Bersama laporan perubahan peraturan API WhatsApp dan menu AI di pasar malam Singapura, ini 3 semakan untuk PKS.",
         "lede": "Aliran kerja AI boleh melaporkan \"Task completed\" sedangkan pesanan tertinggal atau diproses dua kali. Tiga semakan untuk perniagaan di Singapura dan Malaysia, berdasarkan perubahan minggu lepas.",
         "eyebrow": "AI · SEMAKAN ALIRAN KERJA", "body": ART8_MS, "next": "LANGKAH SETERUSNYA", "cta": "Nak semak sama ada aliran kerja AI anda benar-benar berjalan?",
         "wa": "Hai Hunter, saya baca catatan anda tentang aliran kerja AI yang melaporkan selesai. Perniagaan kami: ____", "cta_note": "Nombor Malaysia +60196273143. Bahasa Inggeris atau Cina. Yuran melalui sebut harga bertulis."}}



# Note published 2026-12-30: How to choose an AI agency in Malaysia (EN approved text; ZH/MS translations).
_KL = '<a href="/ai-agency-kuala-lumpur/">%s</a>'
_CO = '<a href="/ai-consulting-malaysia/">%s</a>'
_CU = '<a href="/custom-ai-development/">%s</a>'

ART9_EN = """
<p>These are the questions I would ask before signing with any AI agency, including us.</p>

<h2>1. Who owns the accounts and the data?</h2>
<p>Your WhatsApp Business account, website, domain, Google Business Profile and customer records should be registered under your business, not the agency's. If the agency holds them, changing vendors later becomes hard.</p>
<p>Ask:</p>
<ul>
<li>Which accounts will be created, and under whose business name?</li>
<li>Where will customer data be stored, and who can access it?</li>
<li>If we stop working together, what do we keep, and how do we get our data out?</li>
</ul>

<h2>2. Who approves what goes to customers?</h2>
<p>AI can draft a reply, a quote or a post. Someone in your business should decide what is sent.</p>
<p>Ask:</p>
<ul>
<li>Does a person approve messages before they reach customers?</li>
<li>What happens when the AI is unsure or gets a question it cannot answer?</li>
<li>Who on our team handles those cases?</li>
</ul>

<h2>3. Which task do we start with?</h2>
<p>A first project should be one recurring task that takes staff time today, such as answering the same WhatsApp questions, preparing quotes, or putting together a weekly report.</p>
<p>Ask:</p>
<ul>
<li>Which task do you suggest we start with, and why that one?</li>
<li>What do you need from us to set it up?</li>
<li>What will not be automated, and why?</li>
</ul>

<h2>4. How will we know it worked?</h2>
<p>Record a few numbers before the project starts, then compare them after. Examples:</p>
<ul>
<li>Time from a customer enquiry to the first reply</li>
<li>Number of enquiries or orders handled per week</li>
<li>Hours spent on a weekly or monthly report</li>
</ul>
<p>Ask the agency to agree on these measures and a review date before work starts.</p>

<h2>5. Who looks after it after launch?</h2>
<p>Customer questions, prices and staff change. Someone needs to update the AI's information and check its answers.</p>
<p>Ask:</p>
<ul>
<li>Who updates the information the AI uses?</li>
<li>How will we hear about errors?</li>
<li>What support is included after launch?</li>
</ul>

<h2>6. What does it cost, and what is included?</h2>
<p>Ask for the scope in writing: what is built, what is maintained, and what costs extra. Prices depend on scope, so compare what each quote includes.</p>

<h2>Where Hunter Foo Media fits</h2>
<p>Hunter Foo Media is an AI agency based in Kuala Lumpur, working with SMEs in Malaysia and Singapore as a Forward Deployed Engineer (FDE). We start by learning how your team works, then advise where AI fits and what to do first. You can start with advice only. Anything that goes out to customers is approved by a person first.</p>
<p>If you want to talk through one task in your business, contact us on WhatsApp at +60 19-627 3143 for a quote.</p>
<p>Related pages: %s, %s, %s.</p>
""" % (_KL % "AI agency in Kuala Lumpur", _CO % "AI consulting in Malaysia", _CU % "Custom AI development in Malaysia")

ART9_ZH = """
<p>以下是我在和任何 AI agency 签约之前会问的问题，包括我们自己。</p>

<h2>1. 账号和资料归谁所有？</h2>
<p>你的 WhatsApp Business 账号、网站、域名、Google Business Profile 和客户记录，应该登记在你的企业名下，而不是 agency 名下。如果这些在 agency 手里，以后换服务商会很麻烦。</p>
<p>可以问：</p>
<ul>
<li>会开哪些账号？登记在哪家企业名下？</li>
<li>客户资料存在哪里？谁能访问？</li>
<li>如果停止合作，我们能保留什么？怎么把资料拿回来？</li>
</ul>

<h2>2. 发给客户的内容由谁批准？</h2>
<p>AI 可以起草回复、报价或帖子。发什么，应该由你企业里的人决定。</p>
<p>可以问：</p>
<ul>
<li>信息发给客户之前，有没有人批准？</li>
<li>AI 不确定，或者遇到答不了的问题时，会怎么处理？</li>
<li>这些情况由我们团队里的谁接手？</li>
</ul>

<h2>3. 从哪一项工作开始？</h2>
<p>第一个项目应该是一项现在就占用员工时间的重复工作，例如回答同样的 WhatsApp 问题、准备报价，或者整理每周报告。</p>
<p>可以问：</p>
<ul>
<li>你建议我们从哪一项工作开始？为什么是这一项？</li>
<li>设置时需要我们提供什么？</li>
<li>哪些不会自动化？为什么？</li>
</ul>

<h2>4. 怎么知道有没有效果？</h2>
<p>项目开始前先记下几个数字，之后再比较。例如：</p>
<ul>
<li>客户咨询到第一次回复要多久</li>
<li>每周处理多少咨询或订单</li>
<li>每周或每月报告要花几个小时</li>
</ul>
<p>开工前，请 agency 一起定好这些衡量方式和复查日期。</p>

<h2>5. 上线后由谁负责？</h2>
<p>客户的问题、价格和员工都会变。需要有人更新 AI 使用的资料，并检查它的回答。</p>
<p>可以问：</p>
<ul>
<li>谁负责更新 AI 使用的资料？</li>
<li>出错时，我们怎么知道？</li>
<li>上线后包含哪些支持？</li>
</ul>

<h2>6. 费用多少？包含什么？</h2>
<p>请对方书面写清范围：建什么、维护什么、哪些另外收费。价格取决于范围，所以要比较每份报价包含什么。</p>

<h2>Hunter Foo Media 怎么做</h2>
<p>Hunter Foo Media 是位于吉隆坡的 AI agency，以驻场 AI 工程师（FDE）的方式服务新马中小企业。我们先了解你的团队怎么做事，再建议哪里适合用 AI、先做什么。可以先只做顾问。任何发给客户的内容，都先由人批准。</p>
<p>如果你想谈谈企业里的一项工作，欢迎 WhatsApp +60 19-627 3143 询价。</p>
<p>相关页面：%s、%s、%s。</p>
""" % (_KL % "吉隆坡 AI 公司", _CO % "马来西亚 AI 顾问服务", _CU % "马来西亚定制 AI 系统开发")

ART9_MS = """
<p>Ini soalan yang saya akan tanya sebelum menandatangani perjanjian dengan mana-mana agensi AI, termasuk kami.</p>

<h2>1. Siapa yang memiliki akaun dan data?</h2>
<p>Akaun WhatsApp Business, laman web, domain, Google Business Profile dan rekod pelanggan anda patut didaftarkan di bawah perniagaan anda, bukan di bawah agensi. Jika agensi yang memegangnya, menukar vendor kemudian menjadi sukar.</p>
<p>Tanya:</p>
<ul>
<li>Akaun mana yang akan dibuka, dan di bawah nama perniagaan siapa?</li>
<li>Di mana data pelanggan akan disimpan, dan siapa boleh mengaksesnya?</li>
<li>Jika kami berhenti bekerjasama, apa yang kami kekalkan, dan bagaimana kami mendapatkan semula data kami?</li>
</ul>

<h2>2. Siapa yang meluluskan apa yang dihantar kepada pelanggan?</h2>
<p>AI boleh menyediakan draf balasan, sebut harga atau hantaran. Seseorang dalam perniagaan anda patut memutuskan apa yang dihantar.</p>
<p>Tanya:</p>
<ul>
<li>Adakah seseorang meluluskan mesej sebelum sampai kepada pelanggan?</li>
<li>Apa yang berlaku apabila AI tidak pasti atau menerima soalan yang tidak dapat dijawabnya?</li>
<li>Siapa dalam pasukan kami yang mengendalikan kes tersebut?</li>
</ul>

<h2>3. Tugasan mana yang kami mulakan dahulu?</h2>
<p>Projek pertama patut berupa satu tugasan berulang yang hari ini mengambil masa staf, seperti menjawab soalan WhatsApp yang sama, menyediakan sebut harga, atau menyusun laporan mingguan.</p>
<p>Tanya:</p>
<ul>
<li>Tugasan mana yang anda cadangkan kami mulakan, dan mengapa tugasan itu?</li>
<li>Apa yang anda perlukan daripada kami untuk menyediakannya?</li>
<li>Apa yang tidak akan diautomasikan, dan mengapa?</li>
</ul>

<h2>4. Bagaimana kami tahu ia berkesan?</h2>
<p>Catat beberapa angka sebelum projek bermula, kemudian bandingkan selepas itu. Contoh:</p>
<ul>
<li>Masa dari pertanyaan pelanggan hingga balasan pertama</li>
<li>Bilangan pertanyaan atau pesanan yang dikendalikan setiap minggu</li>
<li>Jam yang digunakan untuk laporan mingguan atau bulanan</li>
</ul>
<p>Minta agensi bersetuju tentang ukuran ini dan tarikh semakan sebelum kerja bermula.</p>

<h2>5. Siapa yang menjaganya selepas dilancarkan?</h2>
<p>Soalan pelanggan, harga dan staf berubah. Seseorang perlu mengemas kini maklumat yang digunakan AI dan menyemak jawapannya.</p>
<p>Tanya:</p>
<ul>
<li>Siapa yang mengemas kini maklumat yang digunakan AI?</li>
<li>Bagaimana kami akan tahu jika ada kesilapan?</li>
<li>Sokongan apa yang termasuk selepas pelancaran?</li>
</ul>

<h2>6. Berapa kosnya, dan apa yang termasuk?</h2>
<p>Minta skop secara bertulis: apa yang dibina, apa yang diselenggara, dan apa yang dikenakan bayaran tambahan. Harga bergantung pada skop, jadi bandingkan apa yang termasuk dalam setiap sebut harga.</p>

<h2>Peranan Hunter Foo Media</h2>
<p>Hunter Foo Media ialah agensi AI yang berpangkalan di Kuala Lumpur, dan bekerja dengan PKS di Malaysia dan Singapura sebagai Forward Deployed Engineer (FDE). Kami bermula dengan memahami cara pasukan anda bekerja, kemudian menasihati di mana AI sesuai dan apa yang perlu dibuat dahulu. Anda boleh bermula dengan nasihat sahaja. Apa-apa yang dihantar kepada pelanggan diluluskan oleh seseorang dahulu.</p>
<p>Jika anda mahu membincangkan satu tugasan dalam perniagaan anda, hubungi kami di WhatsApp +60 19-627 3143 untuk sebut harga.</p>
<p>Halaman berkaitan: %s, %s, %s.</p>
""" % (_KL % "Agensi AI di Kuala Lumpur", _CO % "Khidmat perundingan AI di Malaysia", _CU % "Pembangunan sistem AI di Malaysia")

ART9 = {"slug": "how-to-choose-an-ai-agency-in-malaysia", "date": "2026-12-30",
  "en": {"title": "How to Choose an AI Agency in Malaysia: Questions to Ask | Hunter Foo Media",
         "h1": "How to choose an AI agency in Malaysia",
         "desc": "Questions to ask before you hire an AI agency in Malaysia: who owns the accounts and data, who approves what goes to customers, where to start, and how to measure the result.",
         "lede": "If you search for an AI agency in Kuala Lumpur or Malaysia, you get a long list. Most agencies describe similar services: chatbots, WhatsApp replies, automation, custom systems. The differences show up later, in who controls the accounts, who checks the output, and whether you can tell if the work helped.",
         "eyebrow": "AI · CHOOSING AN AGENCY", "body": ART9_EN, "next": "NEXT STEP", "cta": "Want to talk through one task in your business?",
         "wa": "Hi Hunter, I read your note on choosing an AI agency. Our business is: ____", "cta_note": "Malaysian number +60196273143. English or Chinese. Fees by written quote."},
  "zh": {"title": "马来西亚怎么选 AI agency？合作前要问的几个问题｜Hunter Foo Media",
         "h1": "马来西亚怎么选 AI agency？",
         "desc": "在马来西亚找 AI agency 之前可以问的问题：账号和资料归谁、发给客户的内容由谁批准、从哪里开始，以及怎么衡量结果。",
         "lede": "如果你搜索吉隆坡或马来西亚的 AI agency，会看到一长串名单。大多数 agency 介绍的服务都差不多：聊天机器人、WhatsApp 回复、自动化、定制系统。差别会在之后显现：谁控制账号，谁检查输出，以及你能不能看出这项工作有没有帮上忙。",
         "eyebrow": "AI · 选择 AI AGENCY", "body": ART9_ZH, "next": "下一步", "cta": "想谈谈你企业里的一项工作？",
         "wa": "你好 Hunter，我看了你写的「马来西亚怎么选 AI agency」。我们的业务是：＿＿", "cta_note": "马来西亚号码 +60196273143。简体中文或英文都行。费用以书面报价为准。"},
  "ms": {"title": "Cara Memilih Agensi AI di Malaysia: Soalan untuk Ditanya | Hunter Foo Media",
         "h1": "Cara memilih agensi AI di Malaysia",
         "desc": "Soalan untuk ditanya sebelum anda mengupah agensi AI di Malaysia: siapa memiliki akaun dan data, siapa meluluskan apa yang dihantar kepada pelanggan, di mana hendak bermula, dan cara mengukur hasilnya.",
         "lede": "Jika anda mencari agensi AI di Kuala Lumpur atau Malaysia, anda akan melihat senarai yang panjang. Kebanyakan agensi menerangkan perkhidmatan yang serupa: chatbot, balasan WhatsApp, automasi, sistem khas. Bezanya muncul kemudian, pada siapa yang mengawal akaun, siapa yang menyemak output, dan sama ada anda dapat tahu kerja itu membantu atau tidak.",
         "eyebrow": "AI · MEMILIH AGENSI", "body": ART9_MS, "next": "LANGKAH SETERUSNYA", "cta": "Mahu membincangkan satu tugasan dalam perniagaan anda?",
         "wa": "Hai Hunter, saya baca catatan anda tentang memilih agensi AI. Perniagaan kami: ____", "cta_note": "Nombor Malaysia +60196273143. Bahasa Inggeris atau Cina. Yuran melalui sebut harga bertulis."},
}

ARTICLES = [
 ART9,
 ART8,
 ART7,
 ART6,
 ART5,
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
  "zh": {"title": "新加坡中小企业投 Meta 招聘广告前要知道的事｜Hunter Foo Media",
         "h1": "新加坡中小企业投 Meta 招聘广告前要知道的事",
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
    return ('\n<article>\n<section class="wrap page-intro">\n<p class="crumbs"><a href="/">%s</a> / <a href="/notes/">%s</a> / %s</p>\n<p class="eyebrow"><i></i>%s</p>\n<h1>%s</h1>\n%s<p class="lede">%s</p>\n'
            '<p class="crumbs" style="margin-top:18px"><time datetime="%s">%s</time> · %s</p>\n</section>\n'
            '<section class="paper"><div class="wrap section prose">\n%s\n<p class="related"><a href="/notes/">← %s</a>%s<a href="/services/">%s</a></p>\n</div></section>\n</article>\n' % (
            h["crumb"], h["h1"].rstrip(".。"), t["h1"], t["eyebrow"], t["h1"], cover_block(lang, a), t["lede"], a["date"], DATE_FMT[lang](a["date"]), BY[lang], t["body"] + faq_block(lang, a), ALL_LABEL[lang],
            "".join('<a href="/notes/%s/">%s</a>' % (b["slug"], b[lang]["h1"]) for b in ARTICLES if b["slug"] != a["slug"]),
            {"en": "Our services", "zh": "看我们的服务", "ms": "Perkhidmatan kami"}[lang])
            + contact(lang, t["next"], t["cta"], t["wa"], t["cta_note"]))
