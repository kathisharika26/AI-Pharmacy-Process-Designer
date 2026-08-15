import { useEffect, useState } from "react";
import axios from "axios";
import jsPDF from "jspdf";
import "./App.css";

const API = "https://ai-pharmacy-process-designer.onrender.com/api";
function App() {
  const [industries, setIndustries] = useState([]);
  const [processes, setProcesses] = useState([]);
  const [selectedIndustry, setSelectedIndustry] = useState("");
  const [selectedProcess, setSelectedProcess] = useState("");
  const [transformation, setTransformation] = useState(null);
  const [loading, setLoading] = useState(false);
  const [aiProcessName, setAiProcessName] = useState("");
  const [aiProcessDescription, setAiProcessDescription] = useState("");
  const [aiResult, setAiResult] = useState(null);
  const [aiLoading, setAiLoading] = useState(false);

  useEffect(() => {
    axios
      .get(`${API}/industries`)
      .then((res) => setIndustries(res.data))
      .catch((err) => console.error("Industries error:", err));

    axios
      .get(`${API}/processes`)
      .then((res) => setProcesses(res.data))
      .catch((err) => console.error("Processes error:", err));
  }, []);

  const loadTransformation = async () => {
    if (!selectedProcess) {
      alert("Please select a process");
      return;
    }

    setLoading(true);

    try {
      const res = await axios.get(
        `${API}/processes/${selectedProcess}/transformation`
      );

      setTransformation(res.data);
    } catch (error) {
      console.error(error);
      alert("Unable to load transformation");
    } finally {
      setLoading(false);
    }
  };

  const filteredProcesses = selectedIndustry
    ? processes.filter(
      (process) =>
        String(process.industry_id) === String(selectedIndustry)
    )
    : [];

  const exportReport = () => {
    if (!transformation) return;

    const doc = new jsPDF();
    let y = 20;

    const addText = (text, x = 20, size = 10, gap = 7) => {
      doc.setFontSize(size);

      const lines = doc.splitTextToSize(text, 165);

      if (y + lines.length * gap > 275) {
        doc.addPage();
        y = 20;
      }

      doc.text(lines, x, y);
      y += lines.length * gap;
    };

    // TITLE
    doc.setFontSize(20);
    doc.text("AI Pharmacy Process Transformation", 20, y);
    y += 12;

    // INDUSTRY
    doc.setFontSize(12);
    addText(
      `Industry: ${transformation.industry.name}`,
      20,
      12,
      8
    );

    addText(
      transformation.industry.description,
      20,
      10,
      7
    );

    y += 5;

    // PROCESS
    doc.setFontSize(14);
    addText(
      `Process: ${transformation.process.name}`,
      20,
      14,
      8
    );

    addText(
      transformation.process.description,
      20,
      10,
      7
    );

    addText(
      `Status: ${transformation.process.status}`,
      20,
      10,
      7
    );

    y += 5;

    // ACTIVITIES
    transformation.activities.forEach((item) => {

      addText(
        `CURRENT ACTIVITY: ${item.activity.name}`,
        20,
        13,
        8
      );

      addText(
        `Description: ${item.activity.description}`,
        20,
        10,
        7
      );

      addText(
        `Role: ${item.activity.role}`,
        20,
        10,
        7
      );

      addText(
        `System: ${item.activity.system}`,
        20,
        10,
        7
      );

      y += 3;

      // PROBLEMS
      addText("CURRENT PROBLEMS", 20, 12, 8);

      item.problems.forEach((problem) => {
        addText(
          `• ${problem.description} [Severity: ${problem.severity}]`,
          25,
          10,
          7
        );
      });

      y += 3;

      // AI OPPORTUNITIES
      addText("AI OPPORTUNITIES", 20, 12, 8);

      item.ai_opportunities.forEach((ai) => {
        addText(
          `• ${ai.name}`,
          25,
          11,
          7
        );

        addText(
          ai.description,
          30,
          10,
          7
        );

        addText(
          `Technology: ${ai.technology}`,
          30,
          10,
          7
        );

        addText(
          `Automation Level: ${ai.automation_level}`,
          30,
          10,
          7
        );
      });

      y += 3;

      // FUTURE ACTIVITIES
      addText("FUTURE AI PROCESS", 20, 12, 8);

      item.future_activities.forEach((future) => {

        addText(
          `• ${future.name}`,
          25,
          11,
          7
        );

        addText(
          future.description,
          30,
          10,
          7
        );

        addText(
          `AI Responsibility: ${future.ai_responsibility}`,
          30,
          10,
          7
        );

        addText(
          `Human Responsibility: ${future.human_responsibility}`,
          30,
          10,
          7
        );

        // BENEFITS
        addText("EXPECTED BENEFITS", 30, 11, 7);

        future.benefits.forEach((benefit) => {

          addText(
            `• ${benefit.name}`,
            35,
            10,
            7
          );

          addText(
            benefit.description,
            40,
            10,
            7
          );

          addText(
            `Expected Impact: ${benefit.expected_impact}`,
            40,
            10,
            7
          );
        });
      });

      y += 3;

      // RESEARCH
      addText("RESEARCH EVIDENCE", 20, 12, 8);

      item.research_sources.forEach((source) => {

        addText(
          `• ${source.title}`,
          25,
          11,
          7
        );

        addText(
          source.summary,
          30,
          10,
          7
        );

        addText(
          `Source: ${source.url}`,
          30,
          10,
          7
        );
      });
    });

    // FOOTER
    if (y > 260) {
      doc.addPage();
    }

    doc.setFontSize(9);
    doc.text(
      "AI Pharmacy Process Transformation Designer",
      20,
      285
    );

    doc.save("AI-Pharmacy-Transformation-Report.pdf");
  };

  const analyzeNewProcess = async () => {
    if (!aiProcessName || !aiProcessDescription) {
      alert("Please enter process name and description");
      return;
    }

    setAiLoading(true);

    try {
      const res = await axios.post(
        `${API}/ai/analyze-process`,
        {
          process_name: aiProcessName,
          process_description: aiProcessDescription,
        }
      );

      setAiResult(res.data);
    } catch (error) {
      console.error("AI analysis error:", error);
      alert("AI analysis failed");
    } finally {
      setAiLoading(false);
    }
  };

  return (
    <div className="app">
      {/* HEADER */}
      <header className="hero">
        <div className="hero-content">
          <div className="badge">AI-POWERED HEALTHCARE</div>

          <h1>AI Pharmacy Process Transformation</h1>

          <p>
            Analyze existing pharmacy workflows and design intelligent
            AI-assisted future processes.
          </p>
        </div>
      </header>

      <main className="container">
        {/* PROCESS SELECTOR */}
        <section className="designer-card">
          <div className="section-title">
            <span className="step-number">01</span>

            <div>
              <h2>Process Designer</h2>
              <p>Select a pharmacy process to analyze and transform.</p>
            </div>
          </div>

          <div className="form-grid">
            <div className="form-group">
              <label>Industry</label>

              <select
                value={selectedIndustry}
                onChange={(e) => {
                  setSelectedIndustry(e.target.value);
                  setSelectedProcess("");
                  setTransformation(null);
                }}
              >
                <option value="">Select industry</option>

                {industries.map((industry) => (
                  <option key={industry.id} value={industry.id}>
                    {industry.name}
                  </option>
                ))}
              </select>
            </div>

            <div className="form-group">
              <label>Process</label>

              <select
                value={selectedProcess}
                onChange={(e) => setSelectedProcess(e.target.value)}
              >
                <option value="">Select a process</option>

                {filteredProcesses.map((process) => (
                  <option key={process.id} value={process.id}>
                    {process.name}
                  </option>
                ))}
              </select>
            </div>
          </div>

          <button
            className="generate-button"
            onClick={loadTransformation}
            disabled={loading}
          >
            {loading ? "Generating Transformation..." : "Generate AI Transformation"}
          </button>
        </section>

        {/* RESULTS */}
        {transformation && (
          <section className="results">
            {/* AI PROCESS ANALYZER */}
            <section className="designer-card ai-analyzer-card">
              <div className="section-title">
                <span className="step-number">02</span>

                <div>
                  <h2>AI Process Analyzer</h2>
                  <p>Enter a new pharmacy process and let AI analyze it.</p>
                </div>
              </div>

              <div className="form-grid">
                <div className="form-group">
                  <label>Process Name</label>

                  <input
                    type="text"
                    value={aiProcessName}
                    onChange={(e) => setAiProcessName(e.target.value)}
                    placeholder="Example: Medication Inventory Management"
                  />
                </div>

                <div className="form-group">
                  <label>Process Description</label>

                  <textarea
                    value={aiProcessDescription}
                    onChange={(e) => setAiProcessDescription(e.target.value)}
                    placeholder="Describe the pharmacy process..."
                    rows="4"
                  />
                </div>
              </div>

              <button
                className="generate-button"
                onClick={analyzeNewProcess}
                disabled={aiLoading}
              >
                {aiLoading ? "Analyzing with AI..." : "✨ Analyze with AI"}
              </button>
            </section>

            {/* PROCESS SUMMARY */}
            <div className="process-summary">
              <div>
                <div className="summary-grid">
                  <div className="summary-card">
                    <span>ACTIVITIES</span>
                    <strong>{transformation.activities.length}</strong>
                    <p>Process activities</p>
                  </div>

                  <div className="summary-card danger-summary">
                    <span>PROBLEMS</span>
                    <strong>
                      {transformation.activities.reduce(
                        (total, item) => total + item.problems.length,
                        0
                      )}
                    </strong>
                    <p>Current challenges</p>
                  </div>

                  <div className="summary-card ai-summary">
                    <span>AI OPPORTUNITIES</span>
                    <strong>
                      {transformation.activities.reduce(
                        (total, item) => total + item.ai_opportunities.length,
                        0
                      )}
                    </strong>
                    <p>Automation opportunities</p>
                  </div>

                  <div className="summary-card future-summary">
                    <span>FUTURE ACTIVITIES</span>
                    <strong>
                      {transformation.activities.reduce(
                        (total, item) => total + item.future_activities.length,
                        0
                      )}
                    </strong>
                    <p>AI-assisted activities</p>
                  </div>
                </div>
                <span className="result-label">PROCESS TRANSFORMATION</span>

                <h2>{transformation.process.name}</h2>

                <p>{transformation.process.description}</p>
              </div>

              <span className="status-badge">
                {transformation.process.status}
              </span>

              <button
                className="export-button"
                onClick={exportReport}
              >
                ↓ Export Report
              </button>
            </div>

            {/* TRANSFORMATION FLOW */}
            <div className="flow">
              <div className="flow-item">
                <span>01</span>
                <strong>Current Process</strong>
              </div>

              <div className="flow-arrow">→</div>

              <div className="flow-item ai-flow">
                <span>02</span>
                <strong>AI Opportunity</strong>
              </div>

              <div className="flow-arrow">→</div>

              <div className="flow-item future-flow">
                <span>03</span>
                <strong>Future Process</strong>
              </div>
            </div>

            {/* ACTIVITIES */}
            {transformation.activities.map((item) => (
              <div className="activity-wrapper" key={item.activity.id}>

                {/* CURRENT ACTIVITY */}
                <div className="card current-card">
                  <div className="card-header">
                    <div>
                      <span className="card-label">CURRENT ACTIVITY</span>

                      <h3>{item.activity.name}</h3>
                    </div>

                    <span className="activity-number">
                      #{item.activity.sequence_order}
                    </span>
                  </div>

                  <p>{item.activity.description}</p>

                  <div className="meta-grid">
                    <div>
                      <span>ROLE</span>
                      <strong>{item.activity.role}</strong>
                    </div>

                    <div>
                      <span>SYSTEM</span>
                      <strong>{item.activity.system}</strong>
                    </div>
                  </div>
                </div>

                {/* PROBLEMS */}
                <div className="card">
                  <div className="card-heading">
                    <span className="icon danger">!</span>

                    <div>
                      <span className="card-label">CURRENT PROBLEMS</span>
                      <h3>Process Challenges</h3>
                    </div>
                  </div>

                  <div className="problem-list">
                    {item.problems.map((problem) => (
                      <div className="problem-card" key={problem.id}>
                        <div className="problem-top">
                          <strong>{problem.description}</strong>

                          <span className="severity">
                            {problem.severity}
                          </span>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>

                {/* AI OPPORTUNITIES */}
                <div className="card ai-section">
                  <div className="card-heading">
                    <span className="icon ai">✦</span>

                    <div>
                      <span className="card-label">AI OPPORTUNITY</span>
                      <h3>Intelligent Automation</h3>
                    </div>
                  </div>

                  <div className="ai-grid">
                    {item.ai_opportunities.map((ai) => (
                      <div className="ai-opportunity" key={ai.id}>
                        <h4>{ai.name}</h4>

                        <p>{ai.description}</p>

                        <div className="tag-row">
                          <span>{ai.technology}</span>

                          <span className="automation">
                            {ai.automation_level} Automation
                          </span>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>

                {/* FUTURE PROCESS */}
                <div className="card future-section">
                  <div className="card-heading">
                    <span className="icon future">✓</span>

                    <div>
                      <span className="card-label">FUTURE STATE</span>
                      <h3>AI-Assisted Process</h3>
                    </div>
                  </div>

                  {item.future_activities.map((future) => (
                    <div className="future-content" key={future.id}>
                      <h4>{future.name}</h4>

                      <p>{future.description}</p>

                      {/* RESPONSIBILITIES */}
                      <div className="responsibility-grid">

                        <div className="responsibility ai-responsibility">
                          <span>AI RESPONSIBILITY</span>

                          <p>{future.ai_responsibility}</p>
                        </div>

                        <div className="responsibility human-responsibility">
                          <span>HUMAN RESPONSIBILITY</span>

                          <p>{future.human_responsibility}</p>
                        </div>

                      </div>

                      {/* BENEFITS */}
                      <div className="benefits-section">
                        <span className="card-label">EXPECTED BENEFITS</span>

                        <div className="benefit-grid">
                          {future.benefits?.map((benefit) => (
                            <div className="benefit-card" key={benefit.id}>
                              <h4>{benefit.name}</h4>

                              <p>{benefit.description}</p>

                              <div className="impact">
                                <span>EXPECTED IMPACT</span>

                                <strong>{benefit.expected_impact}</strong>
                              </div>
                            </div>
                          ))}
                        </div>
                      </div>
                    </div>
                  ))}
                </div>

                {/* RESEARCH */}
                <div className="card research-section">
                  <div className="card-heading">
                    <span className="icon research">↗</span>

                    <div>
                      <span className="card-label">RESEARCH EVIDENCE</span>
                      <h3>Supporting Sources</h3>
                    </div>
                  </div>

                  <div className="research-grid">
                    {item.research_sources.map((source) => (
                      <div className="research-card" key={source.id}>
                        <span className="source-type">
                          {source.source_type}
                        </span>

                        <h4>{source.title}</h4>

                        <p>{source.summary}</p>

                        <a
                          href={source.url}
                          target="_blank"
                          rel="noreferrer"
                        >
                          View Research Source →
                        </a>
                      </div>
                    ))}
                  </div>
                </div>

              </div>
            ))}
          </section>
        )}
      </main>

      <footer>
        <p>AI Pharmacy Process Transformation Designer</p>
        <span>AI + Human Collaboration • Healthcare Process Innovation</span>
      </footer>
    </div>
  );
}

export default App;