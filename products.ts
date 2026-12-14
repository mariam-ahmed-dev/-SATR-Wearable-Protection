// Structured, bilingual product data. All content is CONCEPTUAL unless stated:
// no prices, availability, dimensions, certifications or validated engineering values.
export interface Bi { ar: string; en: string }
export type Status = 'prototype' | 'concept' | 'proposed' | 'hold'

export interface Hotspot { id: number; x: number; y: number; name: Bi; role: Bi; relation: Bi; status: Status }
export interface MediaItem { src: string; webp: string; alt: Bi; caption: Bi }
export interface Product {
  slug: 'belt' | 'vest'
  name: Bi; tagline: Bi; summary: Bi; status: Status
  hero: MediaItem
  exploded: MediaItem
  hotspots: Hotspot[]
  gallery: MediaItem[]
  protection: Bi[]
  materials: Bi[]
  design: Bi[]
  limits: Bi[]
  opaque?: boolean // hero image has its own studio backdrop (not a transparent cut-out)
  modelUrl?: string // set to a real GLB path when an actual 3D model exists
}

export const statusLabel: Record<Status, Bi> = {
  prototype: { ar: 'نموذج أولي', en: 'Prototype' },
  concept: { ar: 'تصور تصميمي', en: 'Concept design' },
  proposed: { ar: 'مقترح', en: 'Proposed' },
  hold: { ar: 'قيد الاعتماد الهندسي', en: 'Engineering hold' },
}

const A = '/product-assets'
const media = (dir: string, file: string, alt: Bi, caption: Bi): MediaItem =>
  ({ src: `${A}/${dir}/${file}.png`, webp: `${A}/${dir}/${file}.webp`, alt, caption })

const beltHero = media('belt', 'SATR_BELT_HERO_V01',
  { ar: 'تصور تصميمي لحزام ساتر الواقي', en: 'Concept render of the SATR Protective Belt' },
  { ar: 'تصور تصميمي — ليس نموذجاً هندسياً معتمداً', en: 'Concept render — not validated CAD' })
const beltExploded = media('belt', 'SATR_BELT_EXPLODED_V01',
  { ar: 'عرض تفكيكي تصوري للحزام', en: 'Conceptual exploded view of the belt' },
  { ar: 'عرض تفكيكي تصوري للطبقات والمكونات', en: 'Conceptual exploded view of layers and components' })
const vestHero = media('vest', 'SATR_VEST_HERO_V01',
  { ar: 'تصور تصميمي لسترة ساتر الواقية', en: 'Concept render of the SATR Protective Vest' },
  { ar: 'تصور تصميمي — ليس نموذجاً هندسياً معتمداً', en: 'Concept render — not validated CAD' })
const vestZones = media('vest', 'SATR_VEST_AIRBAG_ZONES_V01',
  { ar: 'مناطق الحماية المقترحة في السترة', en: 'Proposed protection zones on the vest' },
  { ar: 'تخطيط تصوري لمناطق الحماية — غير مُصمَّم هندسياً ولا مُتحقَّق منه', en: 'Conceptual protection layout — not engineered or validated' })

export const products: Product[] = [
  {
    slug: 'belt',
    name: { ar: 'حزام ساتر الواقي', en: 'SATR Protective Belt' },
    tagline: { ar: 'اتجاه النموذج الأولي الرئيسي', en: 'The primary prototype direction' },
    summary: {
      ar: 'حزام يُرتدى حول الخصر يجمع بين الاستشعار الحركي والذكاء المدمج ومفهوم استجابة وقائية عند منطقتي الورك الجانبيتين.',
      en: 'A waist-worn belt combining motion sensing, embedded intelligence and a protective-response concept over the two lateral hip zones.',
    },
    status: 'prototype',
    hero: beltHero, exploded: beltExploded,
    gallery: [beltHero, beltExploded],
    hotspots: [
      { id: 1, x: 16.7, y: 9.4, status: 'concept',
        name: { ar: 'غلاف النسيج التقني الخارجي', en: 'Outer technical textile shell' },
        role: { ar: 'الطبقة الظاهرة التي تغطي المكونات وتحمل التفاصيل الجمالية والعلامة.', en: 'The visible layer covering the components and carrying the finish and branding.' },
        relation: { ar: 'يحيط ببقية الطبقات.', en: 'Encloses the remaining layers.' } },
      { id: 2, x: 16.4, y: 27.1, status: 'concept',
        name: { ar: 'بطانة الراحة الداخلية', en: 'Inner comfort lining' },
        role: { ar: 'طبقة ملامسة للجسم لتحسين الراحة عند الارتداء لفترات طويلة.', en: 'Body-contact layer intended to improve comfort during extended wear.' },
        relation: { ar: 'تقع بين الجسم وبقية المكونات.', en: 'Sits between the body and the other components.' } },
      { id: 3, x: 17.3, y: 42, status: 'hold',
        name: { ar: 'حجرة الحماية', en: 'Protective compartment' },
        role: { ar: 'حيّز مخصص لمفهوم الحماية الهوائية عند الورك الجانبي.', en: 'Space reserved for the pneumatic protection concept over the lateral hip.' },
        relation: { ar: 'مرتبط بوحدة التحكم من الناحية المفاهيمية فقط.', en: 'Related to the controller at concept level only.' } },
      { id: 4, x: 21.1, y: 53.5, status: 'proposed',
        name: { ar: 'وحدة استشعار الحركة', en: 'Motion sensor module' },
        role: { ar: 'تقيس التسارع والدوران (مقياس تسارع وجيروسكوب) وفق خط الأساس المقترح.', en: 'Measures acceleration and rotation (accelerometer and gyroscope) per the proposed baseline.' },
        relation: { ar: 'تغذي وحدة التحكم بالقراءات.', en: 'Feeds readings to the controller.' } },
      { id: 5, x: 71, y: 56.8, status: 'proposed',
        name: { ar: 'غلاف وحدة التحكم المدمجة', en: 'Embedded controller enclosure' },
        role: { ar: 'تحتضن منطق تحليل الحركة وتقييم الأحداث المحتملة.', en: 'Houses the motion-analysis and candidate-event evaluation logic.' },
        relation: { ar: 'تستقبل من المستشعر وتعتمد على البطارية.', en: 'Receives from the sensor and depends on the battery.' } },
      { id: 6, x: 19.9, y: 63.5, status: 'concept',
        name: { ar: 'مسارات التوصيل', en: 'Wiring channels' },
        role: { ar: 'مسارات مخصصة لتوجيه الكابلات داخل الحزام.', en: 'Dedicated paths for routing cables inside the belt.' },
        relation: { ar: 'تربط المستشعر ووحدة التحكم والبطارية. المسار الفعلي غير محدد.', en: 'Link sensor, controller and battery. Actual routing is undefined.' } },
      { id: 7, x: 74.5, y: 67, status: 'proposed',
        name: { ar: 'حجرة البطارية', en: 'Battery compartment' },
        role: { ar: 'مخصصة للطاقة الكهربائية للإلكترونيات.', en: 'Reserved for electrical power for the electronics.' },
        relation: { ar: 'تغذي وحدة التحكم والمستشعر. السعة والنوع غير محددين.', en: 'Powers controller and sensor. Capacity and type are undefined.' } },
      { id: 8, x: 18.1, y: 79.5, status: 'concept',
        name: { ar: 'الحزام الأساسي القابل للتعديل', en: 'Adjustable base strap' },
        role: { ar: 'الهيكل الذي يحمل المكونات ويسمح بضبط المقاس.', en: 'The structure that carries the components and allows size adjustment.' },
        relation: { ar: 'يربط بقية الطبقات بالجسم.', en: 'Anchors the other layers to the body.' } },
      { id: 9, x: 83, y: 89.8, status: 'concept',
        name: { ar: 'نظام التثبيت', en: 'Fastening structure' },
        role: { ar: 'مشبك لتثبيت الحزام وفكّه بسهولة.', en: 'A buckle for fastening and releasing the belt easily.' },
        relation: { ar: 'يغلق حلقة الحزام حول الخصر.', en: 'Closes the belt loop around the waist.' } },
    ],
    protection: [
      { ar: 'منطقة الورك الجانبية اليسرى', en: 'Left lateral hip zone' },
      { ar: 'منطقة الورك الجانبية اليمنى', en: 'Right lateral hip zone' },
    ],
    materials: [
      { ar: 'نسيج تقني (اتجاه تصميمي: تيل عميق)', en: 'Technical textile (design direction: deep teal)' },
      { ar: 'تفاصيل نحاسية (اتجاه تصميمي)', en: 'Copper detailing (design direction)' },
      { ar: 'المواد الفعلية والمواصفات لم تُعتمد بعد.', en: 'Actual materials and specifications are not yet approved.' },
    ],
    design: [
      { ar: 'هيكل منحنٍ يتناسب مع الخصر', en: 'Curved structure shaped for the waist' },
      { ar: 'منطقة أمامية مركزية تحمل كلمة SATR', en: 'Central front surface carrying the SATR wordmark' },
      { ar: 'غلاف إلكترونيات مدمج بدل صندوق بارز', en: 'Integrated electronics enclosure rather than a protruding box' },
      { ar: 'سيور قابلة للتعديل بمشابك نحاسية', en: 'Adjustable straps with copper buckles' },
    ],
    limits: [
      { ar: 'الصور تصورية وليست نموذجاً هندسياً معتمداً.', en: 'Images are conceptual and not validated CAD.' },
      { ar: 'آلية الحماية الهوائية قيد الاعتماد الهندسي.', en: 'The pneumatic protection mechanism is on engineering hold.' },
      { ar: 'ساتر لا يمنع السقوط ولا يضمن الوقاية من الكسور.', en: 'SATR does not prevent falls or guarantee fracture prevention.' },
      { ar: 'لا توجد أسعار أو توافر تجاري أو شهادات معلنة.', en: 'No prices, commercial availability or certifications are announced.' },
    ],
  },
  {
    slug: 'vest',
    name: { ar: 'سترة ساتر الواقية', en: 'SATR Protective Vest' },
    tagline: { ar: 'تصور بديل لتغطية أوسع للجذع', en: 'An alternative concept with wider torso coverage' },
    summary: {
      ar: 'سترة خفيفة تُرتدى فوق الجذع، تستكشف مناطق حماية متعددة. هي تصور تصميمي ولم تُعتمد هندسياً.',
      en: 'A lightweight torso garment exploring multiple protection zones. It is a design concept and has not been engineered or approved.',
    },
    status: 'concept',
    opaque: true,
    hero: vestHero, exploded: vestZones,
    gallery: [vestHero, vestZones],
    hotspots: [
      { id: 1, x: 66.8, y: 8.6, status: 'concept',
        name: { ar: 'منطقة الرأس والرقبة', en: 'Head and neck zone' },
        role: { ar: 'حجرة محيطة بالرقبة من الخارج في التخطيط المقترح.', en: 'A chamber wrapping the neck from the outside in the proposed layout.' },
        relation: { ar: 'مفهوم فقط؛ لا توجد دراسة هندسية.', en: 'Concept only; no engineering study exists.' } },
      { id: 2, x: 80.1, y: 26.6, status: 'concept',
        name: { ar: 'منطقة الكتف والعضد', en: 'Shoulder and upper-arm zone' },
        role: { ar: 'حجرات خارجية على الكتفين والجزء العلوي من الذراعين.', en: 'External chambers over the shoulders and upper arms.' },
        relation: { ar: 'مفهوم فقط؛ لم يُتحقق منه.', en: 'Concept only; not validated.' } },
      { id: 3, x: 75.8, y: 47.3, status: 'concept',
        name: { ar: 'منطقة الصدر والأضلاع', en: 'Chest and rib zone' },
        role: { ar: 'حجرات أمامية تغطي الصدر والأضلاع في التخطيط المقترح.', en: 'Front chambers covering chest and ribs in the proposed layout.' },
        relation: { ar: 'مفهوم فقط؛ لم يُتحقق منه.', en: 'Concept only; not validated.' } },
      { id: 4, x: 75.8, y: 64.3, status: 'concept',
        name: { ar: 'منطقة الجذع الجانبي والورك', en: 'Lateral torso and hip zone' },
        role: { ar: 'حجرات جانبية على جانبي الجذع وحتى الورك.', en: 'Side chambers along the torso down to the hip.' },
        relation: { ar: 'تتقاطع مع منطقتي الورك في حزام ساتر.', en: 'Overlaps with the lateral hip zones of the SATR Belt.' } },
      { id: 5, x: 73.7, y: 86.1, status: 'concept',
        name: { ar: 'منطقة أسفل الظهر والورك', en: 'Lower-back and hip zone' },
        role: { ar: 'حجرة حلقية أسفل الظهر والوركين.', en: 'A ring-shaped chamber around the lower back and hips.' },
        relation: { ar: 'مفهوم فقط؛ لم يُتحقق منه.', en: 'Concept only; not validated.' } },
    ],
    protection: [
      { ar: 'الرأس والرقبة', en: 'Head and neck' },
      { ar: 'الكتف والعضد', en: 'Shoulder and upper arm' },
      { ar: 'الصدر والأضلاع', en: 'Chest and ribs' },
      { ar: 'الجذع الجانبي والورك', en: 'Lateral torso and hip' },
      { ar: 'أسفل الظهر والورك', en: 'Lower back and hip' },
    ],
    materials: [
      { ar: 'نسيج تقني خفيف (اتجاه تصميمي)', en: 'Lightweight technical textile (design direction)' },
      { ar: 'ألواح جرافيت وتفاصيل نحاسية (اتجاه تصميمي)', en: 'Graphite panels and copper accents (design direction)' },
      { ar: 'المواد الفعلية والمواصفات لم تُعتمد بعد.', en: 'Actual materials and specifications are not yet approved.' },
    ],
    design: [
      { ar: 'بنية خفيفة للجذع مع تعديل جانبي', en: 'Lightweight torso structure with side adjustment' },
      { ar: 'حجرة إلكترونيات مخفية', en: 'Concealed electronics compartment' },
      { ar: 'مناطق حماية مدمجة في الخياطة', en: 'Protective zones integrated into the quilting' },
    ],
    limits: [
      { ar: 'تخطيط مناطق الحماية تصوري وغير مُصمَّم هندسياً أو مُتحقَّق منه طبياً.', en: 'The zone layout is conceptual, not engineered and not medically validated.' },
      { ar: 'لا يوجد ما يضمن الحماية في أي منطقة.', en: 'Nothing here guarantees protection in any zone.' },
      { ar: 'لا تعتمد مواصفات السترة على مواصفات SATR Hip.', en: 'Vest specifications are independent of SATR Hip specifications.' },
      { ar: 'لا توجد أسعار أو توافر تجاري أو شهادات معلنة.', en: 'No prices, commercial availability or certifications are announced.' },
    ],
  },
]

export const getProduct = (slug?: string) => products.find((p) => p.slug === slug)
