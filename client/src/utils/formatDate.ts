export function formatDate(dateStr: string): string {
  if (!dateStr) {
    return dateStr;
  }

  // Parse as UTC midnight to avoid local-timezone date shifts.
  const date = new Date(`${dateStr}T00:00:00Z`);

  if (Number.isNaN(date.getTime())) {
    return dateStr;
  }

  return new Intl.DateTimeFormat("en-GB", {
    day: "numeric",
    month: "short",
    year: "numeric",
    timeZone: "UTC",
  }).format(date);
}
