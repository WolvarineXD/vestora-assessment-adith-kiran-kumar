import { useState } from "react";

function App() {

  const [enquiryId, setEnquiryId] = useState("");
  const [result, setResult] = useState<any[]>([]);

  async function searchEnquiry() {

    const response = await fetch(
      `http://127.0.0.1:8000/enquiries/${enquiryId}/matches`
    );

    const data = await response.json();

    if (!response.ok) {
      alert("Enquiry not found");
      return;
    }

    setResult(data);
  }

  return (
    <div>

      <h1>Enquiry Management</h1>

      <input
        type="text"
        placeholder="Enter Enquiry ID"
        value={enquiryId}
        onChange={(e) => setEnquiryId(e.target.value)}
      />

      <button onClick={searchEnquiry}>
        Search
      </button>

      <h2>Matching Enquiries</h2>

      {result.map((item, index) => (
        <div key={index}>
          <p>ID: {item.enquiry_id}</p>
          <p>Name: {item.name}</p>
          <p>Phone: {item.phone}</p>
          <p>Email: {item.email}</p>
          <p>Brand: {item.brand}</p>
          <hr />
        </div>
      ))}

    </div>
  );
}

export default App;