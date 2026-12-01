with open(r"c:\Users\asuso\Desktop\Github Repos\Practice\music-recommender\frontend\components\ExplanationModal.tsx", "r", encoding="utf-8") as f:
    c = f.read()

target = '''            <div className={styles.section}>
              <h3 className={styles.sectionTitle}>Acoustic Profile Alignment</h3>
              <table className={styles.featureTable}>
                <thead>
                  <tr>
                    <th>Feature</th>
                    <th>Seed</th>
                    <th>Rec</th>
                    <th>Alignment</th>
                  </tr>
                </thead>
                <tbody>
                  {Object.entries(data.feature_comparison).map(([feat, comp]) => (
                    <tr key={feat}>
                      <td className={styles.featureName}>{feat}</td>
                      <td>{feat === "tempo" ? comp.seed.toFixed(1) : (comp.seed * 100).toFixed(0) + "%"}</td>
                      <td>{feat === "tempo" ? comp.recommended.toFixed(1) : (comp.recommended * 100).toFixed(0) + "%"}</td>
                      <td>
                        {comp.similar ? (
                          <span className={styles.matchPill}>
                            <Check size={12} style={{ marginRight: 4, verticalAlign: "middle" }} />
                            Strong Match
                          </span>
                        ) : (
                          <span className={styles.complementaryPill}>Complementary</span>
                        )}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>'''

replacement = '''            <div className={styles.section}>
              <h3 className={styles.sectionTitle}>Acoustic Profile Alignment</h3>
              <table className={styles.featureTable}>
                <thead>
                  <tr>
                    <th>Feature</th>
                    <th>Seed</th>
                    <th>Rec</th>
                    <th>Alignment</th>
                  </tr>
                </thead>
                <tbody>
                  {Object.entries(data.feature_comparison).map(([feat, comp]) => {
                    const isInst = feat === "instrumentalness";
                    const formatVal = (val: number) => {
                      if (feat === "tempo") return `${val.toFixed(1)} BPM`;
                      const pct = (val * 100).toFixed(0);
                      if (isInst) {
                        return val >= 0.5 ? `${pct}% (Inst)` : `${pct}% (Vocal)`;
                      }
                      return `${pct}%`;
                    };

                    const featureLabels: Record<string, string> = {
                      danceability: "Danceability",
                      energy: "Energy",
                      valence: "Valence (Positivity)",
                      acousticness: "Acousticness",
                      instrumentalness: "Instrumentalness (No Vocals)",
                      speechiness: "Speechiness",
                      tempo: "Tempo",
                    };

                    return (
                      <tr key={feat}>
                        <td className={styles.featureName}>{featureLabels[feat] || feat}</td>
                        <td>{formatVal(comp.seed)}</td>
                        <td>{formatVal(comp.recommended)}</td>
                        <td>
                          {comp.similar ? (
                            <span className={styles.matchPill}>
                              <Check size={12} style={{ marginRight: 4, verticalAlign: "middle" }} />
                              Strong Match
                            </span>
                          ) : (
                            <span className={styles.complementaryPill}>Complementary</span>
                          )}
                        </td>
                      </tr>
                    );
                  })}
                </tbody>
              </table>
              <p style={{
                fontSize: "11px",
                color: "var(--text-muted, #9CA3AF)",
                marginTop: "10px",
                lineHeight: "1.4",
              }}>
                ℹ️ <strong>Spotify Instrumentalness Note:</strong> Values measure confidence that a track contains <em>no vocal content</em>. Vocal-driven tracks (rock, pop, hip-hop) naturally score near 0%, while non-vocal tracks (classical, ambient, EDM) score above 50%.
              </p>
            </div>'''

if target in c:
    c = c.replace(target, replacement, 1)
    print("Replaced LF")
elif target.replace("\n", "\r\n") in c:
    c = c.replace(target.replace("\n", "\r\n"), replacement.replace("\n", "\r\n"), 1)
    print("Replaced CRLF")
else:
    print("Target not found!")

with open(r"c:\Users\asuso\Desktop\Github Repos\Practice\music-recommender\frontend\components\ExplanationModal.tsx", "w", encoding="utf-8") as f:
    f.write(c)

