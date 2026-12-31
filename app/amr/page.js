export const dynamic = "force-dynamic";

export default async function Page() {
  const res = await fetch("http://localhost:8080/fhir/Observation?_count=500", {
    cache: "no-store",
  });
  const bundle = await res.json();
  const rows = (bundle.entry || [])
    .map((e) => e.resource)
    .filter((o) => o.specimen);

  return (
    <table border="1" cellPadding="6">
      <thead>
        <tr>
          <th>Isolate</th>
          <th>Organism</th>
          <th>Antibiotic</th>
          <th>Result</th>
        </tr>
      </thead>
      <tbody>
        {rows.map((o) => (
          <tr key={o.id}>
            <td>{o.specimen.reference.split("/")[1]}</td>
            <td>{o.valueString}</td>
            <td>{o.code.text}</td>
            <td>{o.interpretation?.[0].coding[0].code}</td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}
