import Breadcrumbs from "@/components/Breadcrumbs";

export interface InfoSection { heading: string; body: string[] }
export interface InfoPageData { title: string; intro: string; sections: InfoSection[] }

export default function InfoPage({ data }: { data: InfoPageData }) {
  return (
    <div className="container">
      <Breadcrumbs items={[{ label: data.title }]} />
      <div className="page-head">
        <h1>{data.title}</h1>
        <p>{data.intro}</p>
      </div>
      <div className="sidebar-layout">
        <aside className="sidebar">
          <h3>On this page</h3>
          <ul>
            {data.sections.map((s, i) => (
              <li key={s.heading}><a href={`#section-${i + 1}`}>{i + 1}. {s.heading}</a></li>
            ))}
          </ul>
        </aside>
        <article className="prose">
          {data.sections.map((s, i) => (
            <section key={s.heading} id={`section-${i + 1}`}>
              <h2>{i + 1}. {s.heading}</h2>
              {s.body.map((p, j) => <p key={j}>{p}</p>)}
            </section>
          ))}
        </article>
      </div>
    </div>
  );
}
