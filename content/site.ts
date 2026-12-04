import videos from "./videos.json";

// ============================================================
//  كل محتوى الموقع هنا — عدّل الملف ده بس عشان تغيّر الكلام أو الروابط.
//  أي رابط فاضي ("") الزرار بتاعه بيختفي تلقائيًا.
// ============================================================

export const person = {
  name: "حمدي الديب",
  latinName: "Hamdy Eldeeb",
  tagline: "كل نجمة كانت في مكان… لحد ما اتجمعت من جديد.",
  heroLine: "نفس الإنسان، اتبنى من جديد.",
  // بطاقة التعريف في صفحة القصة
  fullName: "حمدي أحمد عبد الرسول إسماعيل الديب",
  job: "فني صيانة أجهزة طبية",
  workplace: "مستشفى كفر الدوار العام",
};

export const links = {
  youtube: "https://www.youtube.com/@hamdyeldee",
  facebook: "https://www.facebook.com/share/1J6HRgC4Vg/",
  tiktok: "https://www.tiktok.com/@hamdyeldeeb9",
  instagram: "https://www.instagram.com/eldeebeldeeb23",
  work: "https://www.facebook.com/profile.php?id=100088481756405", // صفحة D.I.P على فيسبوك (اللينك في الموقع بيفتح صفحة /work/)
  studio: "https://eldeebeldeeb35-afk.github.io/clacket-studio/", // استوديو كلاكت
  email: "", // TODO: إيميل للتواصل
};

export const youtubeChannelId = "UCbmQG5ZloQge0MkvPRsVxRw";

// ---------- قايمة «طباعة واستوديو» في أعلى كل صفحة ----------
// href اللي بيبدأ بـ "/" صفحة جوّه الموقع؛ غير كده لينك لموقع تاني.
export const ventures = [
  { key: "dip", label: "طباعة", name: "D.I.P", note: "تصميم وفصل ألوان وطباعة سلك سكرين", href: "/work/" },
  { key: "studio", label: "استوديو", name: "Studio Klakit", note: "استوديو تصوير بالساعة", href: "https://eldeebeldeeb35-afk.github.io/clacket-studio/" },
] as const;

// ---------- صفحة D.I.P (تصميم وفصل ألوان وطباعة) ----------
export const work = {
  brand: "D.I.P",
  role: "تصميم وفصل ألوان وطباعة سلك سكرين",
  intro:
    "بجهّز التصميمات لطباعة الملابس بالسلك سكرين: بفصل كل تصميم لألوانه، لون لكل شاشة، عشان يطلع على القماش زي ما اتصمم بالظبط. بشتغل فصل الألوان لمطبعتي ولأي مطبعة تانية، وبطبع في مطبعة D.I.P.",
  services: [
    { title: "تصميم للملابس", text: "تصميمات تيشيرتات وهوديز وشعارات، متجهّزة من الأول عشان تتطبع." },
    { title: "فصل ألوان للمطابع", text: "تقسيم التصميم لشاشات، لون لكل شاشة، وتجهيز الدرجات عشان التفاصيل ما تضيعش. لمطبعتك أو لمطبعتي." },
    { title: "طباعة في مطبعة D.I.P", text: "طباعة سلك سكرين على الملابس، بنفس الألوان اللي اتفصلت." },
  ],
  workflow: ["التصميم", "فصل الألوان", "تجهيز الشاشات", "الطباعة", "التسليم"],
};

// ---------- أسعار D.I.P الثابتة (بالجنيه) ----------
// فصل الألوان بيتحسب باللون (ملفات الفصل بس، من غير طباعة).
// طباعة الأفلام اختيارية وبتتحسب بالورقة، مقاس A3.
// طباعة السلك سكرين مالهاش سعر ثابت: العميل يرفع الرسمة ويكتب عدد القطع، وحمدي يحدد سعر القطعة.
export const dipPricing = {
  separationPerColor: 35,
  filmSize: "A3",
  film: {
    none: { label: "من غير طباعة أفلام", price: 0 },
    calc: { label: "طباعة على ورق كلك", price: 20 },
    white: { label: "طباعة على ورق أبيض", price: 10 },
  },
};

// ---------- حسابات العملاء (Firebase) ----------
// انسخ القيم دي من Firebase Console → Project settings → Your apps → Web app.
// القيم دي مش سرية (بتتبعت لأي متصفح)؛ الحماية في قواعد firestore.rules.
// طول ما apiKey فاضي، صفحة الحساب بتقول إن التسجيل لسه ما اتفعّلش.
export const firebaseConfig = {
  apiKey: "AIzaSyBK1wDR7C29rZN1ORu5ablmfil0ps8-OCA",
  authDomain: "hamdy-eldeeb.firebaseapp.com",
  projectId: "hamdy-eldeeb",
  storageBucket: "hamdy-eldeeb.firebasestorage.app",
  messagingSenderId: "793462526216",
  appId: "1:793462526216:web:c638485a5ab8de97c71cbd",
};

// ---------- مسار المحتوى: «لسه في رجوع» ----------
export const journey = {
  title: "لسه في رجوع",
  intro:
    "مش محاضرات، ومش حد واقف فوق بيحكم على حد. دي حكايات ناس تاهت، وأجّلت، وقالت «بعدين»… وبعدين رجعت.",
  philosophy: [
    { title: "صادقة", text: "القصة بتتحكي زي ما هي، باللحظة الصعبة قبل الحلوة." },
    { title: "هادية", text: "من غير صريخ ولا تخويف. الهدوء بيوصل أبعد." },
    { title: "من غير وعظ", text: "مفيش «لازم» و«المفروض». فيه إنسان بيحكي لإنسان." },
    { title: "الباب مفتوح", text: "الرسالة كلها في جملة: مهما بعدت… لسه في رجوع." },
  ],
  // إزاي الحلقة بتتعمل: من الفكرة لحد ما تشوفها
  making: {
    title: "من الفكرة لحد ما تشوفها",
    intro: "كل حلقة بتعدّي على نفس الطريق: فكرة، وسيناريو، وإنتاج، ومونتاج، ونشر. شغل فرد واحد من أول سطر لآخر ثانية.",
    workflow: ["الفكرة", "السيناريو", "الإنتاج", "المونتاج", "النشر"],
    skills: [
      { title: "كتابة وحكي", text: "سيناريو قائم على قصة حقيقية، وبداية تشد من أول ثانيتين." },
      { title: "إنتاج بالذكاء الاصطناعي", text: "مشاهد وشخصيات ثابتة الملامح بأدوات الصور والفيديو." },
      { title: "مونتاج", text: "إيقاع وصوت وترجمة على الشاشة، ونسخة لكل منصة." },
      { title: "منصات ونمو", text: "ريلز من كل حلقة، ومتابعة الأرقام وتطوير اللي بينجح." },
    ],
    stats: [
      { value: "١٢", label: "حلقة في السلسلة" },
      { value: "٥–٧", label: "ريلز من كل حلقة" },
      { value: "٤", label: "منصات" },
    ],
  },
};

// Episodes and shorts come from content/videos.json, which the deploy workflow
// refreshes from the channel's YouTube feed every few hours
// (scripts/fetch-videos.mjs). Edit that file to fix a title or add a duration.
export const series = {
  firstEpisode: "2026-11-17",
  everyDays: 7,
  total: 12,
  episodes: videos.episodes as { n: number; title: string; videoId?: string; duration?: string }[],
};

// newest first; the page shows the latest four
export const shorts = (videos.shorts as { id: string; title: string }[]).slice(0, 4);

export const siteUrl = "https://eldeebeldeeb35-afk.github.io/adjop/";
export const subscribeUrl = `${"https://www.youtube.com/@hamdyeldee"}?sub_confirmation=1`;

// WhatsApp share link: matches the "ابعتها لحد محتاج يسمعها" call to action
export const whatsappShare = (title: string, url: string) =>
  `https://wa.me/?text=${encodeURIComponent(`${title}\n${url}`)}`;
