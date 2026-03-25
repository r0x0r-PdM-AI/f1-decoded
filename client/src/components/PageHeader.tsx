type PageHeaderProps = {
  title: string;
  subtitle?: string;
};

export default function PageHeader({ title, subtitle }: PageHeaderProps) {
  return (
    <div className="mb-8">
      <h1 className="font-display text-5xl uppercase tracking-wide text-accent-white">{title}</h1>
      {subtitle ? (
        <p className="font-body text-sm uppercase tracking-widest text-silver-400 mt-1">{subtitle}</p>
      ) : null}
    </div>
  );
}
