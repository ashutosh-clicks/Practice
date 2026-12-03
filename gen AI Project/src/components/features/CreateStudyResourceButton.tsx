"use client";

import { useState, useEffect } from "react";
import { useRouter } from "next/navigation";
import Link from "next/link";
import { Plus, X, Loader2, FileText, Sparkles, ArrowRight } from "lucide-react";

export interface MaterialOption {
  _id: string;
  title: string;
}

interface Props {
  resourceType: "flashcards" | "quiz" | "notes";
  materials: MaterialOption[];
}

const CONFIG = {
  flashcards: {
    buttonLabel: "Create Flashcards",
    modalTitle: "Generate Flashcard Deck",
    modalSubtitle: "Choose a study material to extract key concepts into flashcards.",
    endpoint: "/api/ai/generate-flashcards",
    idKey: "deckId",
    routePrefix: "/flashcards",
  },
  quiz: {
    buttonLabel: "Create Quiz",
    modalTitle: "Generate Practice Quiz",
    modalSubtitle: "Choose a study material to create multiple-choice questions.",
    endpoint: "/api/ai/generate-quiz",
    idKey: "quizId",
    routePrefix: "/quizzes",
  },
  notes: {
    buttonLabel: "Create Revision Notes",
    modalTitle: "Generate Revision Notes",
    modalSubtitle: "Choose a study material to summarize into exam-ready notes.",
    endpoint: "/api/ai/generate-notes",
    idKey: "notesId",
    routePrefix: "/notes",
  },
} as const;

export function CreateStudyResourceButton({ resourceType, materials }: Props) {
  const router = useRouter();
  const cfg = CONFIG[resourceType];

  const [isOpen, setIsOpen] = useState(false);
  const [selectedMaterialId, setSelectedMaterialId] = useState<string>(
    materials[0]?._id ?? ""
  );
  const [isGenerating, setIsGenerating] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!selectedMaterialId && materials.length > 0) {
      setSelectedMaterialId(materials[0]._id);
    }
  }, [materials, selectedMaterialId]);

  useEffect(() => {
    if (!isOpen) return;
    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === "Escape" && !isGenerating) {
        setIsOpen(false);
      }
    };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, [isOpen, isGenerating]);

  const handleGenerate = async () => {
    if (!selectedMaterialId || isGenerating) return;
    setIsGenerating(true);
    setError(null);

    try {
      const res = await fetch(cfg.endpoint, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ materialId: selectedMaterialId }),
      });

      const data = await res.json();
      if (!res.ok) {
        throw new Error(data.error || "Generation failed. Please try again.");
      }

      const createdId = data[cfg.idKey];
      setIsOpen(false);
      router.refresh();
      if (createdId) {
        router.push(`${cfg.routePrefix}/${createdId}`);
      }
    } catch (err: any) {
      setError(err.message || "An unexpected error occurred.");
      setIsGenerating(false);
    }
  };

  return (
    <>
      <button
        type="button"
        onClick={() => {
          setError(null);
          setIsOpen(true);
        }}
        style={{
          display: "inline-flex",
          alignItems: "center",
          gap: "var(--space-2)",
          padding: "var(--space-3) var(--space-5)",
          backgroundColor: "var(--primary-color)",
          color: "white",
          border: "none",
          borderRadius: "var(--radius-md)",
          fontSize: "var(--text-sm)",
          fontWeight: "var(--weight-medium)",
          cursor: "pointer",
          flexShrink: 0,
        }}
      >
        <Plus size={18} />
        <span>{cfg.buttonLabel}</span>
      </button>

      {isOpen && (
        <div
          role="presentation"
          onClick={() => !isGenerating && setIsOpen(false)}
          style={{
            position: "fixed",
            inset: 0,
            backgroundColor: "rgba(0, 0, 0, 0.55)",
            backdropFilter: "blur(4px)",
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            padding: "var(--space-4)",
            zIndex: 200,
          }}
        >
          <div
            role="dialog"
            aria-modal="true"
            aria-labelledby="create-resource-title"
            onClick={(e) => e.stopPropagation()}
            style={{
              width: "100%",
              maxWidth: "480px",
              backgroundColor: "var(--surface-raised)",
              border: "1px solid var(--border-color)",
              borderRadius: "var(--radius-xl)",
              boxShadow: "var(--shadow-xl)",
              overflow: "hidden",
            }}
          >
            <div
              style={{
                display: "flex",
                alignItems: "flex-start",
                justifyContent: "space-between",
                gap: "var(--space-4)",
                padding: "var(--space-5) var(--space-6)",
                borderBottom: "1px solid var(--border-color)",
              }}
            >
              <div>
                <h2
                  id="create-resource-title"
                  style={{
                    fontSize: "var(--text-lg)",
                    fontWeight: "var(--weight-semibold)",
                    margin: 0,
                  }}
                >
                  {cfg.modalTitle}
                </h2>
                <p
                  className="text-muted"
                  style={{
                    fontSize: "var(--text-sm)",
                    margin: "var(--space-1) 0 0 0",
                  }}
                >
                  {cfg.modalSubtitle}
                </p>
              </div>
              <button
                type="button"
                aria-label="Close modal"
                disabled={isGenerating}
                onClick={() => setIsOpen(false)}
                style={{
                  background: "none",
                  border: "none",
                  color: "var(--text-muted)",
                  cursor: isGenerating ? "not-allowed" : "pointer",
                  padding: "var(--space-1)",
                  display: "flex",
                }}
              >
                <X size={18} />
              </button>
            </div>

            <div style={{ padding: "var(--space-6)" }}>
              {materials.length === 0 ? (
                <div style={{ textAlign: "center", padding: "var(--space-4) 0" }}>
                  <FileText
                    size={40}
                    style={{
                      color: "var(--text-disabled)",
                      margin: "0 auto var(--space-3)",
                    }}
                  />
                  <p
                    style={{
                      fontSize: "var(--text-sm)",
                      color: "var(--text-muted)",
                      marginBottom: "var(--space-5)",
                    }}
                  >
                    You need at least one uploaded study material (PDF) before
                    generating with AI.
                  </p>
                  <Link
                    href="/study-materials"
                    onClick={() => setIsOpen(false)}
                    style={{
                      display: "inline-flex",
                      alignItems: "center",
                      gap: "var(--space-2)",
                      padding: "var(--space-3) var(--space-5)",
                      backgroundColor: "var(--primary-color)",
                      color: "white",
                      borderRadius: "var(--radius-md)",
                      fontSize: "var(--text-sm)",
                      fontWeight: "var(--weight-medium)",
                      textDecoration: "none",
                    }}
                  >
                    <span>Upload Study Material</span>
                    <ArrowRight size={16} />
                  </Link>
                </div>
              ) : (
                <div
                  style={{
                    display: "flex",
                    flexDirection: "column",
                    gap: "var(--space-4)",
                  }}
                >
                  <div style={{ display: "flex", flexDirection: "column", gap: "var(--space-2)" }}>
                    <label
                      htmlFor="material-select"
                      style={{
                        fontSize: "var(--text-sm)",
                        fontWeight: "var(--weight-medium)",
                      }}
                    >
                      Select Study Material
                    </label>
                    <select
                      id="material-select"
                      value={selectedMaterialId}
                      disabled={isGenerating}
                      onChange={(e) => setSelectedMaterialId(e.target.value)}
                      style={{
                        width: "100%",
                        padding: "var(--space-3) var(--space-4)",
                        backgroundColor: "var(--surface)",
                        color: "var(--text-primary)",
                        border: "1px solid var(--border-color)",
                        borderRadius: "var(--radius-md)",
                        fontSize: "var(--text-sm)",
                      }}
                    >
                      {materials.map((m) => (
                        <option key={m._id} value={m._id}>
                          {m.title}
                        </option>
                      ))}
                    </select>
                  </div>

                  {error && (
                    <div
                      style={{
                        padding: "var(--space-3)",
                        backgroundColor: "rgba(220, 38, 38, 0.1)",
                        color: "#DC2626",
                        border: "1px solid rgba(220, 38, 38, 0.3)",
                        borderRadius: "var(--radius-md)",
                        fontSize: "var(--text-sm)",
                      }}
                    >
                      {error}
                    </div>
                  )}

                  <div
                    style={{
                      display: "flex",
                      justifyContent: "flex-end",
                      gap: "var(--space-3)",
                      marginTop: "var(--space-2)",
                    }}
                  >
                    <button
                      type="button"
                      disabled={isGenerating}
                      onClick={() => setIsOpen(false)}
                      style={{
                        padding: "var(--space-2) var(--space-4)",
                        backgroundColor: "transparent",
                        color: "var(--text-muted)",
                        border: "1px solid var(--border-color)",
                        borderRadius: "var(--radius-md)",
                        fontSize: "var(--text-sm)",
                        cursor: isGenerating ? "not-allowed" : "pointer",
                      }}
                    >
                      Cancel
                    </button>
                    <button
                      type="button"
                      disabled={isGenerating || !selectedMaterialId}
                      onClick={handleGenerate}
                      style={{
                        display: "inline-flex",
                        alignItems: "center",
                        gap: "var(--space-2)",
                        padding: "var(--space-2) var(--space-5)",
                        backgroundColor: "var(--primary-color)",
                        color: "white",
                        border: "none",
                        borderRadius: "var(--radius-md)",
                        fontSize: "var(--text-sm)",
                        fontWeight: "var(--weight-medium)",
                        cursor: isGenerating ? "not-allowed" : "pointer",
                        opacity: isGenerating ? 0.75 : 1,
                      }}
                    >
                      {isGenerating ? (
                        <>
                          <Loader2 className="animate-spin" size={16} />
                          <span>Generating with Gemini...</span>
                        </>
                      ) : (
                        <>
                          <Sparkles size={16} />
                          <span>Generate</span>
                        </>
                      )}
                    </button>
                  </div>
                </div>
              )}
            </div>
          </div>
        </div>
      )}
    </>
  );
}
