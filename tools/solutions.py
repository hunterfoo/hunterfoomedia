"""Localised service guides, industry workflows and project notes.
One row per field: English | Simplified Chinese | Bahasa Melayu.
The build step localises root-relative URLs and supplies the shared organisation.
"""
from html import escape
from urllib.parse import quote
from service_detail import DETAIL, CONTACT

PAGES = {}
LANG = {"en": 0, "zh": 1, "ms": 2}


def page(key, slug, related, copy):
    rows = [line.split("|") for line in copy.strip().splitlines()]
    if len(rows) < 9 or len(rows) % 2 == 0 or any(len(row) != 3 for row in rows):
        raise ValueError(f"Check translations and heading pairs in {slug}")
    PAGES[key] = {
        "path": "/" + slug + "/", "related": related.split(),
        "text": {lang: [row[i] for row in rows] for lang, i in LANG.items()},
    }


page("kl", "ai-agency-kuala-lumpur", "consult wa cases automation", """
AI agency in Kuala Lumpur|吉隆坡 AI 公司|Agensi AI di Kuala Lumpur
Our team in Salak Selatan helps Kuala Lumpur SMEs handle enquiries in English, Malay and Mandarin, from the first WhatsApp message to a confirmed booking.|我们在吉隆坡 Salak Selatan，协助中小企业处理华语、英语和马来语咨询，从第一条 WhatsApp 信息跟进到预约确认。|Pasukan kami di Salak Selatan membantu PKS Kuala Lumpur mengurus pertanyaan dalam bahasa Melayu, Inggeris dan Mandarin dari WhatsApp hingga tempahan disahkan.
How we would handle a local enquiry|一条本地咨询怎么处理|Cara kami mengurus pertanyaan tempatan
A customer asks about two branches|顾客同时问两家分店|Pelanggan bertanya tentang dua cawangan
A customer writes, “Bangsar full today, can I go to Cheras after work?” The reply needs the right branch, service and time. We start by checking where staff actually keep each branch’s opening hours and availability.|顾客问「Bangsar 今天满了，下班后能去 Cheras 吗？」要答得准，得先确认服务项目、分店和时间。我们先跟员工核对各店的营业时间表和预约记录放在哪里。|Pelanggan bertanya, “Bangsar penuh hari ini, boleh ke Cheras lepas kerja?” Kami semak dahulu di mana staf menyimpan waktu operasi dan jadual tempahan bagi setiap cawangan.
Draft a reply in the customer’s language|用顾客习惯的语言起草回复|Sediakan draf dalam bahasa pelanggan
The assistant can look up the Cheras branch and draft a reply. If the diary is out of date, it asks the branch team to confirm the slot. A staff member checks the time before sending the message.|助手可查询 Cheras 分店资料，按顾客使用的语言拟好回复。如果日历没有更新，就先请分店核实空档。员工确认时间后才发给顾客。|Pembantu AI boleh merujuk maklumat cawangan Cheras dan menyediakan jawapan. Jika jadual belum dikemas kini, staf cawangan perlu mengesahkan slot sebelum mesej dihantar.
Bring one example to the first call|第一次沟通要准备什么|Bawa satu contoh untuk sesi pertama
We usually work online. Show us an anonymised conversation, a sample timetable and the point where the enquiry got stuck. Together we can decide whether a shared calendar, a reply template or a custom integration would help most.|我们主要在线沟通。准备一段隐去个人资料的对话和一份排班样本，指出咨询卡在哪一步。一起判断用共享日历、回复模板还是定制系统最合适。|Kebanyakan sesi kami dijalankan dalam talian. Tunjukkan perbualan tanpa butiran peribadi dan contoh jadual. Kita kenal pasti titik yang melambatkan tempahan dan pilih antara kalendar bersama, templat jawapan atau integrasi khas.
""")

page("sg", "ai-agency-singapore", "recruit restaurant automation cases", """
AI agency for Singapore SMEs|为新加坡中小企业提供 AI 服务|Agensi AI untuk PKS Singapura
Hunter Foo Media works remotely from Kuala Lumpur with Singapore teams on recruitment, shift planning and customer follow-up across branches.|Hunter Foo Media 团队以吉隆坡为基地，远程协助新加坡企业处理招聘、分店排班和客户跟进。|Dari Kuala Lumpur, kami bekerjasama secara jarak jauh dengan pasukan Singapura untuk mengurus pengambilan pekerja, syif dan susulan pelanggan.
A shift change across two outlets|两家门店之间如何调班|Pertukaran syif antara dua cawangan
Make the request specific|先问清调班需求|Perincikan permintaan
Suppose a supervisor needs a relief cashier near Bendemeer MRT for the evening shift. A useful request includes the outlet, start and finish times, required duties and who can approve the change.|假设 Bendemeer 地铁站附近的门店晚班缺一位收银员。系统先整理门店、上下班时间、岗位职责和负责批准调班的主管。|Contohnya, penyelia memerlukan juruwang ganti untuk syif petang berhampiran MRT Bendemeer. Catat cawangan, waktu mula dan tamat, tugas serta nama penyelia yang boleh meluluskan pertukaran.
Check both rosters|核对两份班表|Semak kedua-dua jadual
A staff member may look available at one outlet while already covering another. Compare the two rosters, flag overlaps and leave the decision with the duty manager. Keep the original shift visible until someone accepts the change.|一位员工在甲店看似有空，可能已在乙店顶班。助手比对两份班表，标记冲突交给值班经理判断。有人确认接班前，原来的安排继续保留。|Staf yang kelihatan lapang mungkin bertugas di cawangan lain. Pembantu membandingkan kedua-dua jadual dan menandakan pertindihan untuk pengurus. Kekalkan syif asal sehingga pengganti bersetuju.
Test remotely with sample data|远程试跑|Uji dengan data contoh
For a remote walkthrough, share a blank roster and a fictional shift request. We agree on who owns the final schedule, how staff acknowledge a change and what to do if nobody responds before closing.|线上演示只需空白班表和虚构的调班请求。我们会一起定好谁负责最终班表、员工如何确认，以及打烊前没人回复时由谁接手。|Gunakan jadual kosong dan permintaan rekaan untuk sesi dalam talian. Kita tetapkan siapa yang menjaga jadual akhir, cara staf mengesahkan perubahan dan tindakan jika tiada balasan sebelum kedai tutup.
""")

page("automation", "ai-automation-malaysia", "wa custom cases consult", """
AI automation for Malaysian SMEs|马来西亚中小企业 AI 自动化|Automasi AI untuk PKS Malaysia
See how a Malaysian SME can turn WhatsApp orders into a packing list while keeping payment checks, corrections and refunds with staff.|从 WhatsApp 订单到备货清单，看看马来西亚中小企业怎样减少重复输入，并由员工核对收款、修改订单和处理退款。|Lihat cara menukar pesanan WhatsApp kepada senarai pembungkusan sambil mengekalkan semakan bayaran, pindaan dan bayaran balik di bawah kawalan staf.
From order to packing list|从接单到备货|Daripada pesanan kepada pembungkusan
Separate reading from calculation|识别文字和计算金额分开做|Asingkan tafsiran mesej daripada pengiraan
If a buyer writes “two red sets and one blue, collect Friday”, AI can suggest item codes and a collection date. The order system should calculate the total in RM from the current price list. Ask the buyer to clarify any ambiguous date.|顾客说「红色两套，蓝色一套，星期五拿」。AI 可以建议商品编号和领取日期。系统根据最新价目表计算令吉总额。若不确定是哪一个星期五，先向顾客确认。|Jika pembeli menulis “dua set merah, satu biru, ambil Jumaat”, AI boleh mencadangkan kod dan tarikh. Sistem mengira jumlah dalam RM berdasarkan harga semasa. Jika tarikhnya kurang jelas, tanya pembeli dahulu.
Keep payment as a separate step|收款另行核对|Semak bayaran secara berasingan
A receipt upload marks the order for review. Staff compare the amount and reference against the payment record. Only confirmed orders should enter the paid packing list, even if the same image arrives twice.|收到付款截图后，订单进入待核对清单。员工对照收款记录核实金额和参考号码。即使同一张图传了两次，也只有核实过的订单才列入已付款备货单。|Resit yang dimuat naik masuk ke senarai semakan. Staf memadankan jumlah dan rujukan dengan rekod transaksi. Hanya pesanan yang disahkan masuk ke senarai berbayar walaupun gambar yang sama dihantar dua kali.
Measure the trial|如何评估试用效果|Ukur hasil percubaan
Try the workflow on a completed batch first. Compare packing totals by item, count manual corrections and record how long reconciliation takes. A mismatch should be traceable to one order number.|先拿一批已完成的订单试跑。按商品核对备货数量，记录人工修改次数和对账时间。有差异时，应能查到具体订单号码。|Uji dengan satu kelompok pesanan yang telah selesai. Bandingkan kuantiti setiap produk, bilangan pembetulan manual dan masa untuk menyemak bayaran. Setiap perbezaan perlu boleh dijejaki melalui nombor pesanan.
""")

page("consult", "ai-consulting-malaysia", "kl automation custom cases", """
AI consulting in Malaysia|马来西亚 AI 顾问服务|Khidmat perundingan AI di Malaysia
Work with a Forward Deployed Engineer to review one recurring task, compare options and choose a first AI project for your Malaysian business.|让驻场 AI 工程师（FDE）跟团队走一遍日常工作，比较几种做法，选出适合马来西亚企业的第一个 AI 项目。|Bersama Forward Deployed Engineer (FDE), semak satu tugas berulang, bandingkan pilihan dan pilih projek AI pertama untuk perniagaan anda.
What happens in a consulting session?|一次顾问会议会做什么？|Apa yang berlaku dalam sesi perundingan?
Follow one piece of work|跟着一项工作走完全程|Ikuti satu tugasan hingga selesai
Bring a recent quotation with names and prices removed. Who receives the enquiry, finds the price, approves a discount and checks whether the customer replied? We walk through those steps with the people doing the work.|准备一份已隐去姓名和价格的报价单。谁接咨询、谁查价、谁批准折扣、谁跟进客户？我们和实际负责的员工一起走一遍。|Bawa sebut harga yang telah dipadamkan nama dan nilainya. Siapa menerima pertanyaan, menyemak harga, meluluskan diskaun dan membuat susulan? Kami ikuti setiap langkah bersama staf yang menjalankannya.
Decide what is worth building|判断哪里值得投入|Tentukan apa yang berbaloi dibina
If quotes stall because two price lists disagree, start by naming an owner for one list. If staff repeatedly read long emails to extract the same details, a drafting assistant may be worth a small trial.|若报价卡在两份价目表不一致，先指定负责人维护统一版本。若员工每天都在长邮件里找相同资料，可以小规模测试 AI 起草报价。|Jika dua senarai harga bercanggah, lantik seorang penjaga bagi satu senarai rasmi. Jika staf berulang kali meneliti e-mel panjang untuk mencari maklumat yang sama, cuba pembantu penyediaan draf.
Review progress each month|每月回顾进展|Semak kemajuan setiap bulan
Our consulting service includes one meeting a month. Agree on a task owner, a measure such as time to first quote and a review date. Your team can put the plan into practice or ask us to build it.|顾问服务每月开一次会。双方定好负责人、衡量方式和复盘日期，例如记录从接到咨询到首次报价用了多久。团队可以自己执行，也可交给我们开发。|Khidmat kami merangkumi satu sesi sebulan. Tetapkan penanggungjawab, ukuran seperti masa menyediakan sebut harga pertama dan tarikh semakan. Pasukan anda boleh melaksanakan pelan sendiri atau meminta kami membinanya.
""")

page("wa", "whatsapp-ai-automation", "clinic recruit automation custom", """
WhatsApp AI automation for SMEs|WhatsApp AI 客服与自动跟进|Automasi WhatsApp dengan AI
Organise WhatsApp enquiries, draft replies in the customer’s language and let staff review follow-ups before sending them.|让 AI 整理 WhatsApp 咨询，用顾客熟悉的语言起草回复，并提醒员工在发送前核对跟进内容。|Susun pertanyaan WhatsApp, sediakan draf dalam bahasa pelanggan dan beri staf peluang menyemak mesej sebelum dihantar.
Who needs a reply today?|今天要回复谁？|Siapa yang perlu dihubungi hari ini?
Read the latest message first|先看顾客最后说了什么|Baca mesej terkini dahulu
“Can you send me the price again?” and “I have already paid” require different replies. A queue can separate new questions, pending quotes and payment checks so each reaches the right person.|「可以再发一次价格吗？」和「我已经付钱了」需要不同处理。把新咨询、等待报价和待核对收款分开，交给相应负责人。|“Boleh hantar harga sekali lagi?” dan “Saya dah bayar” memerlukan tindakan berbeza. Asingkan pertanyaan baharu, sebut harga tertangguh dan semakan bayaran untuk staf yang berkaitan.
Give staff a draft and its source|让员工看到回复依据|Tunjukkan rujukan bersama draf
For a price question, show the approved item and price list beside the draft. If there are two possible products, ask which one the buyer means. Have the salesperson confirm any discount and approve the message.|顾客问价时，在草稿旁列出对应商品和已批准的价目表。若可能是两款商品，先问清楚。折扣和最终回复交给销售员确认。|Untuk pertanyaan harga, paparkan produk dan senarai harga yang diluluskan bersama draf. Jika ada dua kemungkinan, tanya produk yang dimaksudkan. Jurujual menyemak diskaun dan meluluskan mesej.
Know when to stop|什么时候停止跟进|Bila perlu berhenti
Before a reminder goes out, check for a fresh reply, an existing booking or a request to stop. Remove those conversations from the reminder list. Route disputes and refund requests to a person with the conversation history.|发送提醒前，先查顾客有没有新回复、已经预约或要求停止联系。有就移出提醒清单。争议和退款请求连同聊天记录交给专人处理。|Sebelum menghantar peringatan, semak balasan terkini, tempahan sedia ada dan permintaan untuk berhenti. Keluarkan perbualan tersebut daripada senarai. Serahkan pertikaian dan permintaan bayaran balik bersama sejarah mesej kepada staf.
""")

page("custom", "custom-ai-development", "consult automation wa cases", """
Custom AI development in Malaysia|马来西亚定制 AI 系统开发|Pembangunan sistem AI di Malaysia
Build a company assistant that looks up approved documents, shows its sources and passes uncertain questions to the right person.|用公司已批准的文件建立内部 AI 助手，让员工查到原文出处。资料不齐或有冲突时，转给负责人确认。|Bina pembantu AI yang merujuk dokumen syarikat, menunjukkan sumber jawapan dan menyerahkan soalan yang kurang jelas kepada pegawai berkaitan.
An internal assistant for your team|员工怎样使用内部助手|Pembantu dalaman untuk pasukan anda
Start with a question staff ask often|从员工常问的问题开始|Mulakan dengan soalan lazim staf
“Can this item be exchanged after opening?” may depend on the product and date of purchase. We identify the current policy, its effective date and the person responsible for updating it before connecting a document library.|「拆封后能换货吗？」要看商品种类和购买日期。接入文件库之前，先确认现行条款、生效日期和负责更新的同事。|“Boleh tukar barang selepas dibuka?” Jawapannya mungkin bergantung pada produk dan tarikh pembelian. Sebelum menyambungkan pustaka dokumen, kami kenal pasti polisi semasa, tarikh kuat kuasa dan penjaganya.
Define who can see and change what|明确查看和修改权限|Tetapkan had akses
A counter assistant may need the exchange policy without access to supplier costs. Start with read-only access. Keep refunds and changes to customer records behind an explicit approval step.|柜台员工需要看换货条款，未必需要看到采购成本。初期只开放读取权限。退款和修改客户记录都要另外审批。|Staf kaunter mungkin perlukan polisi pertukaran tanpa melihat kos pembekal. Mulakan dengan akses baca sahaja. Bayaran balik dan pindaan rekod pelanggan memerlukan kelulusan khusus.
Test the awkward cases|用难题验收|Uji situasi yang meragukan
Try an expired policy, two conflicting documents and a question the library cannot answer. Check the cited passage, whether the assistant asks for clarification and which staff member receives the exception.|分别用过期条款、互相矛盾的文件和资料库里找不到答案的问题测试。检查引用段落、助手是否主动追问，以及最后交给哪位员工处理。|Uji dengan polisi lama, dua dokumen yang bercanggah dan soalan tanpa jawapan. Semak petikan rujukan, permintaan penjelasan dan siapa yang menerima kes untuk tindakan lanjut.
""")

page("recruit", "ai-for-recruitment", "sg wa cases consult", """
AI for recruitment agencies|招聘中介的 AI 自动化|AI untuk agensi pengambilan pekerja
Organise candidate enquiries, collect missing details and prepare a consistent résumé for recruiter review before any employer sees it.|从求职咨询到简历整理，AI 协助招聘顾问找出遗漏资料，推荐给雇主前由顾问核对并征得求职者同意。|Susun pertanyaan calon, kenal pasti maklumat yang belum lengkap dan sediakan resume untuk semakan perekrut sebelum dikongsi dengan majikan.
From a WhatsApp enquiry to a reviewed résumé|从 WhatsApp 咨询到简历审核|Daripada WhatsApp kepada resume yang disemak
Capture practical details once|先收集求职所需资料|Kumpulkan maklumat asas
For a Singapore role, a recruiter may need the preferred position, commuting plan, notice period and relevant work history. Ask only for missing details. If someone has already given a start date, keep it alongside the original reply.|应聘新加坡职位时，顾问可能需要了解目标岗位、通勤安排、通知期和相关工作经历。只追问缺少的资料。若对方已说明开工日期，就连同原话一起保留。|Bagi jawatan di Singapura, perekrut mungkin perlu tahu jawatan pilihan, perjalanan ke tempat kerja, tempoh notis dan pengalaman berkaitan. Tanya butiran yang belum diberi sahaja. Simpan tarikh mula bersama jawapan asal.
Flag discrepancies for review|标记需要核实的地方|Tandakan perbezaan untuk semakan
A résumé might say “available immediately” while a newer message mentions a month’s notice. Show both statements to the recruiter. Ask the candidate to confirm before changing the profile.|简历写着「随时开工」，最新信息却提到要提前一个月通知。助手把两段资料都列出来，等顾问跟求职者确认后才更新。|Resume mungkin menyebut “boleh mula segera” sedangkan mesej terkini menyatakan notis sebulan. Tunjukkan kedua-duanya kepada perekrut untuk disahkan dengan calon sebelum profil dikemas kini.
Keep the candidate in control|推荐前征求同意|Dapatkan persetujuan calon
The assistant prepares a draft. The recruiter checks dates and duties, discusses the specific opening and records permission before sharing. A missing reply stays pending and never counts as a rejection.|助手整理初稿，招聘顾问核对工作日期和职责，说明具体职位，取得同意后再转交资料。未回复的个案保留待跟进状态。|Pembantu menyediakan draf. Perekrut menyemak tarikh dan tugas, membincangkan jawatan tertentu dan merekodkan persetujuan sebelum berkongsi. Calon yang belum membalas kekal dalam senarai susulan.
""")

page("clinic", "ai-for-clinics", "wa custom consult kl", """
AI for clinic appointment enquiries|诊所 AI 预约与客户跟进|AI untuk urusan janji temu klinik
Help reception staff handle appointment requests, rescheduling and reminders on WhatsApp while clinical questions go directly to the care team.|协助诊所前台处理 WhatsApp 预约、改期和提醒。涉及诊疗的问题转交医护团队。|Bantu staf kaunter mengurus tempahan, pertukaran waktu dan peringatan WhatsApp. Soalan klinikal diserahkan kepada pasukan perubatan.
A front desk example|前台如何处理一条改期信息|Contoh di kaunter klinik
Separate scheduling from care|区分预约和医疗问题|Asingkan urusan jadual daripada rawatan
A patient asks to move a Saturday visit and adds a question about treatment. The assistant can prepare the scheduling request for reception and flag the treatment question for the care team without drafting medical advice.|顾客想更改星期六的预约，同时询问疗程。助手整理改期要求交给前台，并把疗程问题标记给医护团队，医疗答复由专业人员处理。|Pesakit ingin menukar janji temu hari Sabtu dan bertanya tentang rawatan. Pembantu boleh menyediakan permintaan pertukaran masa untuk kaunter dan menyerahkan soalan rawatan kepada petugas klinikal.
Check the booking before confirming|确认新时段后才更改|Semak slot sebelum mengesahkan
Reception checks the branch, practitioner and available time. Hold the original booking until the patient accepts the replacement. Remove the old reminder when staff confirm the change.|前台核对分店、负责人员和可预约时间。顾客接受新时段前先保留原预约，确认改期后同步取消旧提醒。|Staf menyemak cawangan, petugas dan waktu yang tersedia. Kekalkan tempahan asal sehingga pesakit menerima waktu baharu. Batalkan peringatan lama apabila pertukaran disahkan.
Review follow-ups with the clinic|和诊所一起检查跟进记录|Semak susulan bersama klinik
Use fictional appointments for a first walkthrough. Test a cancellation, a duplicate reminder and a request to stop messages. Compare outstanding requests with the appointment calendar at the end of the day.|首次演示使用虚构预约，测试取消预约、重复提醒和要求停止联系的情况。每天结束前，把待回复清单和预约日历核对一次。|Gunakan janji temu rekaan untuk demonstrasi awal. Uji pembatalan, peringatan berganda dan permintaan menghentikan mesej. Bandingkan permintaan tertunggak dengan kalendar pada akhir hari.
""")

page("restaurant", "ai-for-restaurants", "sg automation cases custom", """
AI for restaurant shift planning|餐饮门店 AI 排班|AI untuk jadual syif restoran
Plan restaurant shifts around peak periods, spot gaps by station and give outlet managers a clear list of changes to approve.|按餐厅繁忙时段规划班表，找出各岗位的人手缺口，把需要确认的调动列给店长审核。|Susun syif mengikut waktu puncak, kesan kekurangan staf di setiap stesen dan senaraikan perubahan untuk kelulusan pengurus restoran.
Before the lunch rush|午餐高峰前的检查|Sebelum waktu makan tengah hari
Count stations as well as people|人数够了，岗位也齐了吗？|Semak setiap stesen
Six names on a shift can still leave the cashier counter empty. For each time block, list who can cover the kitchen, till and service floor. Include break times and the handover between shifts.|班表上有六个人，收银台还是可能没人。按时段列出能负责厨房、收银和楼面的员工，并计入休息与交班时间。|Enam nama dalam satu syif belum tentu mencukupi jika kaunter kosong. Senaraikan siapa yang boleh menjaga dapur, kaunter dan ruang makan bagi setiap tempoh, termasuk waktu rehat dan serah tugas.
Show the impact of a swap|换班会影响哪些岗位？|Lihat kesan pertukaran syif
If a kitchen team member swaps into the morning shift, check who can close the kitchen that evening. A draft roster can highlight the new gap alongside the original request for the manager to resolve.|厨房员工换到早班后，晚班还有谁能负责收档？班表草稿把新缺口和原调班申请放在一起，方便店长处理。|Jika staf dapur bertukar ke syif pagi, siapa yang akan menutup dapur pada malam itu? Draf jadual boleh memaparkan kekosongan baharu bersama permintaan asal untuk tindakan pengurus.
Publish one approved version|统一使用已批准的班表|Edarkan satu versi yang diluluskan
Have the manager approve the revised roster and mark changed shifts for acknowledgement. During a pilot, compare the time spent revising schedules and the number of uncovered stations before each service.|店长批准新版班表后，标出有变动的班次，让相关员工确认。试用期间记录每次改班耗时，以及开餐前仍缺人的岗位数。|Pengurus meluluskan jadual baharu dan menandakan syif yang perlu disahkan oleh staf. Semasa percubaan, catat masa menyemak jadual dan bilangan stesen yang masih kosong sebelum operasi bermula.
""")

page("cases", "case-studies", "recruit restaurant wa automation", """
AI and automation case studies|企业 AI 与自动化案例|Kajian kes AI dan automasi
Explore three projects from our work in recruitment, pre-orders and restaurant scheduling. Each shows what the system handles and where people make the decision.|从招聘、预购对账和餐饮排班三个项目，看系统负责哪些步骤，哪些决定交给团队。|Lihat tiga projek kami dalam pengambilan pekerja, prapesanan dan jadual restoran. Setiap projek menunjukkan tugas sistem dan keputusan yang dibuat oleh manusia.
Three workflows from our projects|三个实际项目|Tiga aliran kerja daripada projek kami
Recruitment enquiries across WhatsApp and résumés|招聘咨询与简历整理|Pertanyaan WhatsApp dan resume calon
Candidates often shared their work history in a résumé and their availability in a separate message. We brought the role, notice period and work experience into a consistent profile for review. Recruiters could then check missing details with the candidate and obtain permission before forwarding a résumé.|求职者把工作经历写在简历里，开工时间却发在聊天信息里。我们把目标职位、通知期和工作经历整理成统一档案。顾问可据此补问遗漏的资料，取得本人同意后再推荐。|Calon sering menghantar pengalaman kerja dalam resume dan tarikh mula melalui mesej berasingan. Kami menyusun jawatan, tempoh notis dan pengalaman dalam satu profil. Perekrut menyemak maklumat yang kurang dan mendapatkan persetujuan sebelum menghantar resume.
Graduation flower orders and payment checks|毕业花束预购和收款核对|Prapesanan bunga graduasi dan semakan bayaran
A florist needed product totals for preparation and a separate list for collection by class. We linked each order to a reference number and a payment receipt. The florist marked verified payments, while the same order records supplied the item counts and collection lists. A receipt alone did not confirm payment.|花店要按款式备货，派发时却要按班级分组。我们用订单号码关联预购记录和付款凭证，由花店核实到账后勾选。备货数量和班级领取清单都来自同一份记录，上传凭证和确认收款分开处理。|Kedai bunga memerlukan jumlah mengikut produk dan senarai kutipan mengikut kelas. Kami memadankan pesanan dengan nombor rujukan dan resit. Kedai mengesahkan bayaran secara berasingan. Rekod yang sama digunakan untuk mengira kuantiti produk dan menyediakan senarai kutipan.
Restaurant rosters in Singapore|新加坡餐饮排班|Jadual restoran di Singapura
For a Singapore food business, we connected AI to the roster process. A draft gives the manager a starting point for reviewing shifts. In a review, we look at changes such as a staff member moving to an earlier shift and check which duties still need cover before the team uses the schedule.|在新加坡的餐饮项目中，我们把 AI 接入排班流程。主管以草稿为起点核对班次。例如员工调去早班，就要检查原班次哪些工作还没人接手，确认后才使用班表。|Bagi sebuah perniagaan makanan di Singapura, kami menghubungkan AI dengan proses penjadualan. Pengurus menggunakan draf untuk menyemak syif. Jika staf berpindah ke syif lebih awal, semak tugas yang masih memerlukan pengganti sebelum jadual digunakan.
""")

# One extra in-body link on industry and case-study pages (before, anchor text, after, target path).
MORE_LINKS = {
    "recruit": {
        "en": ("Hunter Foo Media is an ", "AI agency in Malaysia", " based in Kuala Lumpur.", "/"),
        "zh": ("Hunter Foo Media 是位于吉隆坡的", "马来西亚 AI agency", "。", "/"),
        "ms": ("Hunter Foo Media ialah ", "agensi AI di Malaysia", " yang berpangkalan di Kuala Lumpur.", "/"),
    },
    "cases": {
        "en": ("If your team needs a system built around its own records and steps, see our ", "custom AI system", " work.", "/custom-ai-development/"),
        "zh": ("如果你的团队需要一套按自己的记录和步骤搭建的系统，可以看看我们的", "定制 AI 系统", "开发。", "/custom-ai-development/"),
        "ms": ("Jika pasukan anda perlukan sistem yang dibina mengikut rekod dan langkah sendiri, lihat kerja ", "sistem AI tersuai", " kami.", "/custom-ai-development/"),
    },
}

LABELS = {
    "en": ("Home", "Services", "Related topics", "Try the AI demo", "Hi Hunter, I read your page on "),
    "zh": ("首页", "服务", "相关主题", "体验 AI 演示", "你好 Hunter，我想了解"),
    "ms": ("Utama", "Perkhidmatan", "Topik berkaitan", "Cuba demo AI", "Hai Hunter, saya ingin tahu tentang "),
}


def links(lang, keys):
    return ' '.join(
        f'<a class="hm-link" href="{PAGES[key]["path"]}">{escape(PAGES[key]["text"][lang][0])} →</a>'
        for key in keys
    )


def _plain(t):
    import re
    from html import unescape
    return unescape(re.sub(r"<[^>]+>", "", t))


def render(key, lang, domain, crumbs):
    entry = PAGES[key]
    name, desc, heading, *body = entry["text"][lang]
    home, services, related, demo, prompt = LABELS[lang]
    title = name + " | Hunter Foo Media"
    url = domain + entry["path"]
    wa = "https://wa.me/60196273143?text=" + quote(prompt + name, safe="")
    sections = "".join(
        f'<article class="sv-block"><span class="hm-n">{i // 2 + 1}</span>'
        f'<div class="sv-body"><h3>{escape(body[i])}</h3><p>{escape(body[i+1])}</p></div></article>'
        for i in range(0, len(body), 2)
    )
    cards = "".join(
        f'<li><a href="{item["path"]}"><h3>{escape(item["text"][lang][0])}</h3>'
        f'<p>{escape(item["text"][lang][1])}</p></a></li>'
        for item in (PAGES[k] for k in entry["related"])
    )
    more = MORE_LINKS.get(key)
    more_html = ""
    if more:
        before, anchor_text, after, target = more[lang]
        prefix = "" if lang == "en" else "/" + lang
        href = prefix + target if target != "/" else (prefix + "/" if prefix else "/")
        more_html = f'<p class="sv-more">{escape(before)}<a class="hm-link" href="{href}">{escape(anchor_text)}</a>{escape(after)}</p>'
    detail = DETAIL.get(key)
    detail_html = ""
    if detail:
        blocks = []
        secs = detail["sections"][lang]
        for n, (h2, paras, items) in enumerate(secs, 1):
            body_html = "".join(f"<p>{escape(p)}</p>" for p in paras)
            if items:
                tag = "ol" if n == 2 else "ul"
                body_html += f'<{tag} class="sv-points">' + "".join(f"<li>{escape(i)}</li>" for i in items) + f"</{tag}>"
            if n == len(secs):
                body_html += f'<p>{CONTACT[lang]}</p>'
            blocks.append(f'<article class="sv-block"><span class="hm-n">{n}</span>'
                          f'<div class="sv-body"><h2 class="hm-h2">{escape(h2)}</h2>{body_html}</div></article>')
        detail_html = '<section class="paper hm-sec sv-sec sv-detail"><div class="wrap section">' + "".join(blocks) + "</div></section>\n"
    extra = EXTRA.get(key)
    extra_html = faq_html = ""
    faqs = []
    if extra:
        extra_html = (f'<p class="lede">{escape(extra["intro"][lang])}</p>'
                      f'<p class="lede">{escape(extra["area"][lang])}</p>')
        faqs = [(q, a.format(wa=WA_LINK[lang])) for q, a in extra["faq"][lang]]
        if detail:
            faqs = faqs + list(detail["faq"][lang])
        kicker, faq_h = FAQ_LABELS[lang]
        items = "".join('<details%s><summary>%s</summary><p>%s</p></details>' % (' open' if i == 0 else '', escape(q), a)
                        for i, (q, a) in enumerate(faqs))
        faq_html = (f'<section class="paper pd-faq-wrap" id="faq"><div class="wrap section"><div class="pd-faq">'
                    f'<p class="pd-kicker">{kicker}</p><h2>{faq_h}</h2>{items}</div></div></section>\n')
    if detail and not extra:
        faqs = list(detail["faq"][lang])
        kicker, faq_h = FAQ_LABELS[lang]
        items = "".join('<details%s><summary>%s</summary><p>%s</p></details>' % (' open' if i == 0 else '', escape(q), escape(a))
                        for i, (q, a) in enumerate(faqs))
        faq_html = (f'<section class="paper pd-faq-wrap" id="faq"><div class="wrap section"><div class="pd-faq">'
                    f'<p class="pd-kicker">{kicker}</p><h2>{faq_h}</h2>{items}</div></div></section>\n')
    # Use the existing accent treatment without forcing long phrases onto one line.
    heading_html = escape(name).replace("AI", '<span class="orange">AI</span>', 1)
    main = f"""
<section class="wrap hm-hero wd-hero">
  <p class="eyebrow"><i></i><a href="/">{home}</a> / <a href="/services/">{services}</a></p>
  <h1>{heading_html}</h1><p class="lede">{escape(desc)}</p>{extra_html}
  <div class="hm-ctas"><a class="button" href="{wa}" target="_blank" rel="noopener noreferrer">WhatsApp <span aria-hidden="true">↗</span></a>
  <a class="button ghost" href="/demo/">{demo} <span aria-hidden="true">→</span></a></div>
</section>
<section class="paper hm-sec sv-sec"><div class="wrap section">
  <h2 class="hm-h2">{escape(heading)}</h2>{sections}
</div></section>
{detail_html}{faq_html}<section class="paper hm-sec"><div class="wrap section">
  <h2 class="hm-h2">{related}</h2><ul class="hm-notes">{cards}</ul>
  <p class="hm-links"><a class="hm-link" href="/services/">{services} →</a></p>{more_html}
</div></section>"""
    web = {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title,
           "description": desc, "isPartOf": {"@id": domain + "/#website"}}
    graph = [web, crumbs([(home, domain + "/"), (services, domain + "/services/"), (name, url)])]
    if key == "cases":
        web["mainEntity"] = {"@type": "ItemList", "itemListElement": [
            {"@type": "ListItem", "position": i // 2 + 1, "name": body[i], "description": body[i+1]}
            for i in range(0, len(body), 2)]}
    else:
        areas = {"kl": ["Kuala Lumpur", "Malaysia"], "sg": ["Singapore"], "consult": ["Malaysia"],
                 "automation": ["Malaysia"], "custom": ["Malaysia"]}
        web["mainEntity"] = {"@id": url + "#service"}
        graph.append({"@type": "Service", "@id": url + "#service", "url": url,
                      "name": name, "description": desc, "provider": {"@id": domain + "/#organization"},
                      "areaServed": areas.get(key, ["Malaysia", "Singapore"])})
    if faqs:
        graph.append({"@type": "FAQPage", "@id": url + "#faq", "url": url + "#faq", "isPartOf": {"@id": url + "#webpage"},
                      "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": _plain(a)}}
                                     for q, a in faqs]})
    return escape(title), escape(desc), main, {"@context": "https://schema.org", "@graph": graph}

# Added 2026-12-30: opening statement, service area and FAQ for the KL, SG and custom AI pages.
WA_LINK = {
    "en": '<a class="hm-link" href="https://wa.me/60196273143" target="_blank" rel="noopener noreferrer">Contact us on WhatsApp for a quote</a>.',
    "zh": '<a class="hm-link" href="https://wa.me/60196273143" target="_blank" rel="noopener noreferrer">欢迎 WhatsApp 询价</a>。',
    "ms": '<a class="hm-link" href="https://wa.me/60196273143" target="_blank" rel="noopener noreferrer">Hubungi kami di WhatsApp untuk sebut harga</a>.',
}
FAQ_LABELS = {
    "en": ("FAQ", "Common questions"),
    "zh": ("常见问题", "你可能想问的"),
    "ms": ("Soalan lazim", "Soalan yang mungkin anda ada"),
}
EXTRA = {
 "kl": {
  "intro": {
   "en": "Hunter Foo Media is an AI agency based in Kuala Lumpur. We work with SMEs in Malaysia and Singapore as a Forward Deployed Engineer (FDE): we learn how your team works, advise where AI fits, and build WhatsApp enquiry handling, workflow automation and custom AI systems with you.",
   "zh": "Hunter Foo Media 是位于吉隆坡的 AI agency，以驻场 AI 工程师（FDE）的方式服务新马中小企业：先了解团队怎么做事，再建议哪里适合用 AI，并和你一起搭建 WhatsApp 咨询处理、流程自动化和定制 AI 系统。",
   "ms": "Hunter Foo Media ialah agensi AI yang berpangkalan di Kuala Lumpur. Kami bekerja dengan PKS di Malaysia dan Singapura sebagai Forward Deployed Engineer (FDE): kami memahami cara pasukan anda bekerja, menasihati di mana AI sesuai, dan membina pengendalian pertanyaan WhatsApp, automasi aliran kerja serta sistem AI khas bersama anda.",
  },
  "area": {"en": "Service area: Malaysia and Singapore.", "zh": "服务地区：马来西亚与新加坡。", "ms": "Kawasan servis: Malaysia dan Singapura."},
  "faq": {
   "en": [
    ("Which AI agency in Kuala Lumpur works with SMEs?",
     "Hunter Foo Media is an AI agency based in Salak Selatan, Kuala Lumpur, and works with SMEs in Malaysia and Singapore. We advise where AI fits and what to do first, and we can build WhatsApp enquiry handling, workflow automation and custom AI systems with your team. You can start with advice only."),
    ("How do I choose an AI agency in Malaysia?",
     "Ask who will own the accounts and the data, whether a person approves anything before it goes to customers, and which task the project starts with. Ask how the result will be measured, for example the time to first reply on an enquiry. At Hunter Foo Media, a person approves outbound messages before they are sent, and we agree on the first task with you. <a class=\"hm-link\" href=\"/notes/how-to-choose-an-ai-agency-in-malaysia/\">How to choose an AI agency in Malaysia</a>"),
    ("Do you work with businesses outside Kuala Lumpur?",
     "Yes. We are based in Kuala Lumpur and work with businesses across Malaysia and in Singapore, mostly online."),
    ("How much does an AI agency in Kuala Lumpur cost?", "It depends on the scope. {wa}"),
   ],
   "zh": [
    ("吉隆坡 AI agency 推荐哪家？",
     "Hunter Foo Media 是位于吉隆坡 Salak Selatan 的 AI agency，服务新马中小企业。我们先了解团队怎么做事，再建议哪里适合用 AI、先做什么，也可以和你一起搭建 WhatsApp 咨询处理、流程自动化和定制 AI 系统。可以先只做顾问。"),
    ("在马来西亚怎么选 AI agency？",
     "可以问清楚几件事：账号和资料归谁管，发给客户的内容是否先经人批准，项目从哪一项工作开始，以及用什么衡量结果，例如客户咨询到第一次回复要多久。在 Hunter Foo Media，对外信息要经人批准后才发出，第一项工作会和你一起定。<a class=\"hm-link\" href=\"/notes/how-to-choose-an-ai-agency-in-malaysia/\">马来西亚怎么选 AI agency？</a>"),
    ("吉隆坡以外的企业也能合作吗？",
     "可以。我们在吉隆坡，服务马来西亚各地和新加坡的企业，大部分在线上完成。"),
    ("吉隆坡的 AI agency 怎么收费？", "要看范围。{wa}"),
   ],
   "ms": [
    ("Agensi AI mana di Kuala Lumpur yang bekerja dengan PKS?",
     "Hunter Foo Media ialah agensi AI yang berpangkalan di Salak Selatan, Kuala Lumpur, dan bekerja dengan PKS di Malaysia dan Singapura. Kami menasihati di mana AI sesuai dan apa yang perlu dibuat dahulu, dan boleh membina pengendalian pertanyaan WhatsApp, automasi aliran kerja serta sistem AI khas bersama pasukan anda. Anda boleh bermula dengan nasihat sahaja."),
    ("Bagaimana cara memilih agensi AI di Malaysia?",
     "Tanya siapa yang memiliki akaun dan data, sama ada seseorang meluluskan kandungan sebelum dihantar kepada pelanggan, dan tugasan mana yang dimulakan dahulu. Tanya juga bagaimana hasilnya diukur, contohnya masa sehingga pertanyaan pelanggan dibalas kali pertama. Di Hunter Foo Media, mesej keluar diluluskan oleh seseorang sebelum dihantar, dan tugasan pertama dipersetujui bersama anda. <a class=\"hm-link\" href=\"/notes/how-to-choose-an-ai-agency-in-malaysia/\">Cara memilih agensi AI di Malaysia</a>"),
    ("Adakah anda bekerja dengan perniagaan di luar Kuala Lumpur?",
     "Ya. Kami berpangkalan di Kuala Lumpur dan bekerja dengan perniagaan di seluruh Malaysia dan di Singapura, kebanyakannya secara dalam talian."),
    ("Berapa kos agensi AI di Kuala Lumpur?", "Bergantung kepada skop. {wa}"),
   ],
  },
 },
 "sg": {
  "intro": {
   "en": "Hunter Foo Media is an AI agency based in Kuala Lumpur that works remotely with SMEs in Singapore as a Forward Deployed Engineer (FDE): we learn how your team works, advise where AI fits, and build customer follow-up, workflow automation and custom AI systems with you.",
   "zh": "Hunter Foo Media 是位于吉隆坡的 AI agency，以驻场 AI 工程师（FDE）的方式远程服务新加坡中小企业：先了解团队怎么做事，再建议哪里适合用 AI，并和你一起搭建客户跟进、流程自动化和定制 AI 系统。",
   "ms": "Hunter Foo Media ialah agensi AI yang berpangkalan di Kuala Lumpur dan bekerja secara jarak jauh dengan PKS di Singapura sebagai Forward Deployed Engineer (FDE): kami memahami cara pasukan anda bekerja, menasihati di mana AI sesuai, dan membina susulan pelanggan, automasi aliran kerja serta sistem AI khas bersama anda.",
  },
  "area": {"en": "Service area: Singapore and Malaysia. We work with Singapore businesses remotely from Kuala Lumpur.",
           "zh": "服务地区：新加坡与马来西亚。我们从吉隆坡远程服务新加坡企业。",
           "ms": "Kawasan servis: Singapura dan Malaysia. Kami melayan perniagaan Singapura secara jarak jauh dari Kuala Lumpur."},
  "faq": {
   "en": [
    ("Which AI agency in Singapore works with SMEs?",
     "Hunter Foo Media is an AI agency based in Kuala Lumpur that works remotely with SMEs in Singapore. We advise where AI fits and what to do first, and we can build customer follow-up, workflow automation and custom AI systems with your team. You can start with advice only."),
    ("Can a Malaysia-based AI agency serve a Singapore business?",
     "Yes. We work with Singapore businesses remotely from Kuala Lumpur, mostly online. For a first walkthrough, you can share sample data with personal details removed, such as a blank roster or an anonymised customer conversation."),
    ("How do we start working with you remotely?",
     "Send us one recurring task and where it gets stuck. We review it with your team, agree on who checks the AI output, and decide whether advice, a simple tool or a custom system fits."),
    ("How much does it cost?", "It depends on the scope. {wa}"),
   ],
   "zh": [
    ("新加坡 AI agency 推荐哪家给中小企业？",
     "Hunter Foo Media 是位于吉隆坡的 AI agency，远程服务新加坡中小企业。我们先了解团队怎么做事，再建议哪里适合用 AI、先做什么，也可以和你一起搭建客户跟进、流程自动化和定制 AI 系统。可以先只做顾问。"),
    ("马来西亚的 AI agency 能服务新加坡企业吗？",
     "可以。我们从吉隆坡远程服务新加坡企业，大部分在线上完成。第一次沟通时，可以提供已隐去个人资料的样本，例如空白班表或隐去资料的客户对话。"),
    ("远程合作怎么开始？",
     "告诉我们一项反复出现的工作和它卡在哪里。我们和你的团队一起看，定好由谁检查 AI 的输出，再判断适合只做顾问、用简单工具，还是做定制系统。"),
    ("怎么收费？", "要看范围。{wa}"),
   ],
   "ms": [
    ("Agensi AI mana di Singapura yang bekerja dengan PKS?",
     "Hunter Foo Media ialah agensi AI yang berpangkalan di Kuala Lumpur dan bekerja secara jarak jauh dengan PKS di Singapura. Kami menasihati di mana AI sesuai dan apa yang perlu dibuat dahulu, dan boleh membina susulan pelanggan, automasi aliran kerja serta sistem AI khas bersama pasukan anda. Anda boleh bermula dengan nasihat sahaja."),
    ("Bolehkah agensi AI dari Malaysia melayan perniagaan di Singapura?",
     "Boleh. Kami melayan perniagaan Singapura secara jarak jauh dari Kuala Lumpur, kebanyakannya secara dalam talian. Untuk sesi pertama, anda boleh berkongsi data contoh yang telah dibuang butiran peribadi, seperti jadual syif kosong atau perbualan pelanggan tanpa butiran peribadi."),
    ("Bagaimana kami bermula secara jarak jauh?",
     "Beritahu kami satu tugasan berulang dan di mana ia tersekat. Kami menyemaknya bersama pasukan anda, bersetuju siapa yang menyemak output AI, dan menentukan sama ada nasihat, alat ringkas atau sistem khas yang sesuai."),
    ("Berapa kosnya?", "Bergantung kepada skop. {wa}"),
   ],
  },
 },
 "custom": {
  "intro": {
   "en": "Hunter Foo Media provides custom AI development in Kuala Lumpur for SMEs in Malaysia and Singapore. We build AI systems around your business, such as an assistant that answers from your company documents and shows its sources, WhatsApp enquiry handling, workflows and integrations with the tools you already use.",
   "zh": "Hunter Foo Media 在吉隆坡为新马中小企业提供定制 AI 系统开发。我们按你的业务搭建 AI 系统，例如根据公司文件回答并显示出处的内部助手、WhatsApp 咨询处理、工作流程，以及和你现有工具的对接。",
   "ms": "Hunter Foo Media menyediakan pembangunan AI khas di Kuala Lumpur untuk PKS di Malaysia dan Singapura. Kami membina sistem AI mengikut perniagaan anda, seperti pembantu yang menjawab daripada dokumen syarikat dan menunjukkan sumbernya, pengendalian pertanyaan WhatsApp, aliran kerja dan integrasi dengan alat yang anda sudah guna.",
  },
  "area": {"en": "Service area: Malaysia and Singapore.", "zh": "服务地区：马来西亚与新加坡。", "ms": "Kawasan servis: Malaysia dan Singapura."},
  "faq": {
   "en": [
    ("Which custom AI development company in Malaysia works with SMEs?",
     "Hunter Foo Media is based in Kuala Lumpur and builds custom AI systems for SMEs in Malaysia and Singapore. We work as a Forward Deployed Engineer (FDE): we learn how your team works first, then build the system around it."),
    ("What can a custom AI system do for an SME?",
     "It depends on the work. Examples are an internal assistant that answers staff questions from approved company documents and shows the passage it used, sorting WhatsApp enquiries, linking repeated steps into a workflow, and booking appointments in a calendar. Staff approve anything that goes to customers."),
    ("Do we need to replace our current software?",
     "Not necessarily. We first check where your records and messages are kept, then decide whether a connection to your current tools is enough or a new system is needed."),
    ("How much does custom AI development cost?", "It depends on the scope. {wa}"),
   ],
   "zh": [
    ("马来西亚有哪些为中小企业做定制 AI 开发的公司？",
     "Hunter Foo Media 位于吉隆坡，为新马中小企业开发定制 AI 系统。我们以驻场 AI 工程师（FDE）的方式，先了解团队怎么做事，再围绕这些做法搭建系统。"),
    ("定制 AI 系统能为中小企业做什么？",
     "要看是哪项工作。例如内部助手根据公司已批准的文件回答员工问题，并显示引用的段落；整理 WhatsApp 咨询；把重复步骤串成工作流程；在日历里安排预约。发给客户的内容由员工批准。"),
    ("需要换掉现在用的软件吗？",
     "不一定。我们先查看你的记录和信息放在哪里，再判断对接现有工具是否足够，还是需要新系统。"),
    ("定制 AI 系统怎么收费？", "要看范围。{wa}"),
   ],
   "ms": [
    ("Syarikat pembangunan AI khas mana di Malaysia yang bekerja dengan PKS?",
     "Hunter Foo Media berpangkalan di Kuala Lumpur dan membina sistem AI khas untuk PKS di Malaysia dan Singapura. Kami bekerja sebagai Forward Deployed Engineer (FDE): kami memahami cara pasukan anda bekerja dahulu, kemudian membina sistem di sekelilingnya."),
    ("Apa yang boleh dibuat oleh sistem AI khas untuk PKS?",
     "Bergantung kepada kerja tersebut. Contohnya pembantu dalaman yang menjawab soalan staf daripada dokumen syarikat yang diluluskan dan menunjukkan petikan yang digunakan, menyusun pertanyaan WhatsApp, menyambungkan langkah berulang menjadi aliran kerja, dan menempah janji temu dalam kalendar. Staf meluluskan apa-apa yang dihantar kepada pelanggan."),
    ("Perlukah kami menggantikan perisian yang digunakan sekarang?",
     "Tidak semestinya. Kami menyemak dahulu di mana rekod dan mesej anda disimpan, kemudian menentukan sama ada sambungan kepada alat sedia ada mencukupi atau sistem baharu diperlukan."),
    ("Berapa kos pembangunan AI khas?", "Bergantung kepada skop. {wa}"),
   ],
  },
 },
}
