/** Подписи к книгам и выпускам: размер файла, длительность, дата.
 *
 *  Единицы («МБ», «мин», «с.») — строки сайта, а не литералы в коде: иначе
 *  библиотека на арабском осталась бы с русскими сокращениями.
 */
export function useMediaFormat() {
  const { t } = useSite()
  const { locale } = useI18n()

  /** «12,4 МБ», «680 КБ». Меньше мегабайта считаем в килобайтах — «0 МБ»
   *  на карточке выглядит поломкой. */
  function fileSize(bytes: number | null): string {
    if (!bytes) return ''
    const mb = bytes / (1024 * 1024)
    if (mb < 1) return `${Math.max(1, Math.round(bytes / 1024))} ${t('library.kb')}`
    const value = new Intl.NumberFormat(locale.value, {
      maximumFractionDigits: mb < 10 ? 1 : 0,
    }).format(mb)
    return `${value} ${t('library.mb')}`
  }

  /** «48 мин». */
  function duration(seconds: number | null): string {
    if (!seconds) return ''
    return `${Math.max(1, Math.round(seconds / 60))} ${t('podcasts.min')}`
  }

  function formatDate(iso: string | null): string {
    if (!iso) return ''
    return new Intl.DateTimeFormat(locale.value === 'ar' ? 'ar' : locale.value, {
      day: 'numeric', month: 'long', year: 'numeric',
    }).format(new Date(iso))
  }

  return { fileSize, duration, formatDate }
}
