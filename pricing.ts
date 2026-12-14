import type { Bi } from './products'
// Source: BOM V1 (2026-12-07) component list as seeded in backend/scripts/seed.py.
// No prices, suppliers or quotations were supplied with the project, so none are shown: every price is NOT AVAILABLE.
export type Evidence = 'VERIFIED_QUOTATION' | 'CURRENT_LISTED_PRICE' | 'ESTIMATED_PRICE' | 'NOT_AVAILABLE' | 'REQUIRES_SUPPLIER_CONFIRMATION'
export const evidenceLabel: Record<Evidence, Bi> = {
  VERIFIED_QUOTATION: { ar: 'عرض سعر مؤكَّد', en: 'Verified quotation' },
  CURRENT_LISTED_PRICE: { ar: 'سعر معلن حالي', en: 'Current listed price' },
  ESTIMATED_PRICE: { ar: 'سعر تقديري', en: 'Estimated price' },
  NOT_AVAILABLE: { ar: 'غير متاح', en: 'Not available' },
  REQUIRES_SUPPLIER_CONFIRMATION: { ar: 'يتطلب تأكيد المورّد', en: 'Requires supplier confirmation' },
}
export type Procurement = 'BUY_NOW' | 'BUY_AFTER_MEASUREMENT' | 'OPTIONAL' | 'ENGINEERING_HOLD'
export const procurementLabel: Record<Procurement, Bi> = {
  BUY_NOW: { ar: 'شراء الآن', en: 'Buy now' },
  BUY_AFTER_MEASUREMENT: { ar: 'بعد القياس', en: 'Buy after measurement' },
  OPTIONAL: { ar: 'اختياري', en: 'Optional' },
  ENGINEERING_HOLD: { ar: 'إيقاف هندسي', en: 'Engineering hold' },
}
export interface BomLine { id: string; name: string; group: 'electronics' | 'power' | 'actuation' | 'mechanical'; status: Procurement; unitPriceEgp: number | null; qty: number | null; evidence: Evidence }
const L = (id: string, name: string, group: BomLine['group'], status: Procurement): BomLine => ({ id, name, group, status, unitPriceEgp: null, qty: null, evidence: 'NOT_AVAILABLE' })
export const bom: BomLine[] = [
  L('E01', 'ESP32 DevKitC / ESP32-WROOM-32E controller', 'electronics', 'BUY_NOW'),
  L('E02', 'GY-521 (MPU-6050) 6-axis IMU module', 'electronics', 'BUY_NOW'),
  L('E03', 'ICM-42688-P breakout (alternative IMU)', 'electronics', 'BUY_AFTER_MEASUREMENT'),
  L('E04', 'SW-420 vibration/shock module', 'electronics', 'OPTIONAL'),
  L('E05', 'Status LEDs', 'electronics', 'BUY_NOW'),
  L('E07', 'Active buzzer module (3.3 V compatible)', 'electronics', 'BUY_NOW'),
  L('E09', '830-point breadboard', 'electronics', 'BUY_NOW'),
  L('E10', 'FR-4 perfboard', 'electronics', 'BUY_NOW'),
  L('E12', 'Regulated 5 V USB supply / power bank', 'electronics', 'BUY_NOW'),
  L('P02', 'Protected battery pack (not selected)', 'power', 'BUY_AFTER_MEASUREMENT'),
  L('P03', 'BMS / protection', 'power', 'BUY_AFTER_MEASUREMENT'),
  L('P04', 'Matched charger', 'power', 'BUY_AFTER_MEASUREMENT'),
  L('P05', 'DC-DC regulator', 'power', 'BUY_AFTER_MEASUREMENT'),
  L('P06', 'Fuse / resettable protection', 'power', 'BUY_AFTER_MEASUREMENT'),
  L('A01', 'Certified inflator assembly', 'actuation', 'ENGINEERING_HOLD'),
  L('A02', 'Gas source', 'actuation', 'ENGINEERING_HOLD'),
  L('A03', 'Electric pump (bench study only)', 'actuation', 'BUY_AFTER_MEASUREMENT'),
  L('A04', 'Pressure sensor', 'actuation', 'BUY_AFTER_MEASUREMENT'),
  L('A05', 'Tubing / fittings', 'actuation', 'ENGINEERING_HOLD'),
  L('A06', 'Vent / exhaust component', 'actuation', 'ENGINEERING_HOLD'),
  L('A07', 'Check / relief components', 'actuation', 'ENGINEERING_HOLD'),
  L('M01', 'Main belt webbing (nylon/polyester, 38–50 mm)', 'mechanical', 'BUY_NOW'),
  L('M02', 'Side-release buckle', 'mechanical', 'BUY_NOW'),
  L('M03', 'Outer cover textile', 'mechanical', 'BUY_NOW'),
  L('M04', 'Inner bladder candidate (TPU film / TPU-coated nylon samples)', 'mechanical', 'BUY_NOW'),
  L('M06', 'EVA comfort spacer (comfort only)', 'mechanical', 'BUY_NOW'),
  L('M07', 'Electronics enclosure', 'mechanical', 'BUY_NOW'),
]
export const costStructure: { key: string; label: Bi; basis: Bi }[] = [
  { key: 'electronics', label: { ar: 'مكونات إلكترونية', en: 'Electronics BOM' }, basis: { ar: 'مجموع (الكمية × سعر الوحدة) لبنود E و P', en: 'Sum(qty × unit price) of E and P lines' } },
  { key: 'mechanical', label: { ar: 'مواد ميكانيكية وأقمشة', en: 'Mechanical, fabric & enclosure' }, basis: { ar: 'بنود M', en: 'M lines' } },
  { key: 'assembly', label: { ar: 'التجميع', en: 'Assembly' }, basis: { ar: 'ساعات عمل × أجر — لم تُحدَّد', en: 'Labour hours × rate — not defined' } },
  { key: 'testing', label: { ar: 'الاختبار', en: 'Testing' }, basis: { ar: 'لم يُحدَّد', en: 'Not defined' } },
  { key: 'packaging', label: { ar: 'التغليف', en: 'Packaging' }, basis: { ar: 'لم يُحدَّد', en: 'Not defined' } },
  { key: 'contingency', label: { ar: 'احتياطي', en: 'Contingency' }, basis: { ar: 'نسبة يحددها فريق الأعمال', en: 'Percentage to be set by the business team' } },
]
