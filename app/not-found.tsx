import Link from "next/link";
export default function NotFound() {
  return (
    <div className="container">
      <div className="page-head" style={{ padding: "60px 0" }}>
        <span style={{ fontSize: "3rem" }} aria-hidden="true">💧</span>
        <h1>Page not found</h1>
        <p>That page does not exist (or has moved). Search the site or start from the tools hub.</p>
        <p>
          <Link href="/tools" className="btn">All 28 tools</Link>{" "}
          <Link href="/" className="btn btn-outline">Homepage</Link>
        </p>
      </div>
    </div>
  );
}
