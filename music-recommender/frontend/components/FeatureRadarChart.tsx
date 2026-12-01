"use client";

import {
  RadarChart,
  Radar,
  PolarGrid,
  PolarAngleAxis,
  PolarRadiusAxis,
  ResponsiveContainer,
  Tooltip,
} from "recharts";
import { AudioFeatures } from "@/types";

interface Props {
  features: AudioFeatures;
}

const FEATURE_CONFIG: {
  key: keyof AudioFeatures;
  label: string;
  tooltipTitle: string;
  max: number;
}[] = [
  { key: "danceability",    label: "Dance",            tooltipTitle: "Danceability",          max: 1 },
  { key: "energy",          label: "Energy",           tooltipTitle: "Energy",                max: 1 },
  { key: "valence",         label: "Valence",          tooltipTitle: "Musical Positivity",    max: 1 },
  { key: "acousticness",    label: "Acoustic",         tooltipTitle: "Acoustic Presence",     max: 1 },
  { key: "instrumentalness",label: "No Vocals (Inst)", tooltipTitle: "Instrumental (No Vocals)", max: 1 },
  { key: "speechiness",     label: "Speech",           tooltipTitle: "Speech / Lyrics",       max: 1 },
];

export default function FeatureRadarChart({ features }: Props) {
  const data = FEATURE_CONFIG.map(({ key, label, tooltipTitle, max }) => {
    const raw = typeof features[key] === "number" ? (features[key] as number) : 0;
    const value = Math.min(100, Math.max(0, Math.round((raw / max) * 100)));
    return {
      subject: label,
      title: tooltipTitle,
      value,
      raw,
      fullMark: 100,
    };
  });

  return (
    <div style={{ width: "100%", height: "100%", position: "relative" }}>
      <ResponsiveContainer width="100%" height="100%">
        <RadarChart data={data} margin={{ top: 6, right: 28, bottom: 6, left: 28 }}>
          <PolarGrid stroke="var(--border, #2D2D2D)" strokeWidth={1} strokeDasharray="2 2" />
          <PolarAngleAxis
            dataKey="subject"
            tick={{
              fill: "var(--text-secondary, #D1D5DB)",
              fontSize: 10,
              fontFamily: "Inter, sans-serif",
              fontWeight: 500,
            }}
          />
          <PolarRadiusAxis
            angle={30}
            domain={[0, 100]}
            tick={false}
            axisLine={false}
          />
          <Radar
            name="Track Audio Profile"
            dataKey="value"
            stroke="#D51007"
            fill="#D51007"
            fillOpacity={0.22}
            strokeWidth={1.75}
            dot={{ r: 2.5, fill: "#D51007", strokeWidth: 1, stroke: "#FFFFFF" }}
          />
          <Tooltip
            contentStyle={{
              background: "var(--surface-raised, #242424)",
              border: "1px solid var(--border, #2D2D2D)",
              borderRadius: "8px",
              fontSize: "12px",
              color: "var(--text-primary, #F9FAFB)",
              boxShadow: "0 8px 24px rgba(0,0,0,0.5)",
              padding: "8px 12px",
            }}
            formatter={(value: any, _name: any, item: any) => {
              const numVal = Number(value) || 0;
              const subject = item?.payload?.subject;

              if (subject === "No Vocals (Inst)") {
                if (numVal >= 50) {
                  return [`${numVal}% • Instrumental (Non-vocal composition)`, "Instrumental"];
                }
                return [`${numVal}% • Vocal track (lyrics present)`, "Instrumental"];
              }
              if (subject === "Speech") {
                return numVal >= 40
                  ? [`${numVal}% • High spoken-word / rap density`, "Speech"]
                  : [`${numVal}% • Melodic vocal`, "Speech"];
              }
              if (subject === "Acoustic") {
                return numVal >= 50
                  ? [`${numVal}% • Organic / acoustic instrumentation`, "Acoustic"]
                  : [`${numVal}% • Electronic / amplified production`, "Acoustic"];
              }
              if (subject === "Valence") {
                return numVal >= 50
                  ? [`${numVal}% • Bright, euphoric & positive`, "Valence"]
                  : [`${numVal}% • Melancholic & emotional`, "Valence"];
              }
              if (subject === "Energy") {
                return [`${numVal}% • Intensity and dynamic drive`, "Energy"];
              }
              if (subject === "Dance") {
                return [`${numVal}% • Rhythmic regularity & beat strength`, "Dance"];
              }

              return [`${numVal}%`, item?.payload?.title || subject];
            }}
          />
        </RadarChart>
      </ResponsiveContainer>
    </div>
  );
}
