from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--runs-dir", default="runs")
    args, _ = parser.parse_known_args()
    return args


def read_json(path: Path) -> dict:
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, payload: dict) -> None:
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")


def read_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rows.append(json.loads(line))
    return rows


def main() -> None:
    args = parse_args()
    st.set_page_config(page_title="evoAgent Control", layout="wide")
    st.title("evoAgent Control Dashboard")

    runs_dir = Path(args.runs_dir)
    runs = sorted([p for p in runs_dir.glob("EXP-*") if (p / "experiment_state.json").exists()], reverse=True)
    if not runs:
        st.info("No experiments found.")
        return

    run_dir = st.sidebar.selectbox("Run", runs, format_func=lambda p: p.name)
    state_path = run_dir / "experiment_state.json"
    state = read_json(state_path)

    st.sidebar.subheader("Controls")
    c1, c2, c3 = st.sidebar.columns(3)
    if c1.button("Pause"):
        state["manual_pause_requested"] = True
        state["status"] = "pause_requested"
        write_json(state_path, state)
    if c2.button("Resume"):
        state["manual_pause_requested"] = False
        state["manual_stop_requested"] = False
        state["status"] = "resume_requested"
        write_json(state_path, state)
    if c3.button("Stop"):
        state["manual_stop_requested"] = True
        state["status"] = "stop_requested"
        write_json(state_path, state)

    jobs = pd.DataFrame(read_jsonl(run_dir / "jobs.jsonl"))
    events = pd.DataFrame(read_jsonl(run_dir / "events.jsonl"))
    scores = pd.DataFrame(read_jsonl(run_dir / "scores.jsonl"))
    population = pd.DataFrame(read_jsonl(run_dir / "population.jsonl"))

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Status", state.get("status", "unknown"))
    m2.metric("Population", state.get("population_size", len(population)))
    m3.metric("Generation", state.get("current_generation", "unknown"))
    m4.metric("Capacity", f"{state.get('soft_capacity', 32)} / {state.get('hard_capacity', 48)}")

    st.subheader("Running Jobs")
    if not jobs.empty:
        st.dataframe(jobs.tail(200), use_container_width=True)
    else:
        st.info("No jobs recorded yet.")

    st.subheader("Heartbeat Monitor")
    heartbeat_rows = []
    for heartbeat in run_dir.glob("agents/*/workspace/**/heartbeat.json"):
        data = read_json(heartbeat)
        data["heartbeat_path"] = str(heartbeat)
        heartbeat_rows.append(data)
    if heartbeat_rows:
        st.dataframe(pd.DataFrame(heartbeat_rows), use_container_width=True)
    else:
        st.info("No heartbeat files found yet.")

    left, right = st.columns(2)
    with left:
        st.subheader("Scores")
        if not scores.empty:
            st.dataframe(scores.tail(200), use_container_width=True)
            if {"benchmark_score", "token_efficiency_score", "survival_score"}.issubset(scores.columns):
                st.plotly_chart(
                    px.scatter(
                        scores,
                        x="token_efficiency_score",
                        y="benchmark_score",
                        color="survival_score",
                        hover_data=["agent_id"],
                        title="Benchmark vs Token Efficiency",
                    ),
                    use_container_width=True,
                )
        else:
            st.info("No score records yet.")
    with right:
        st.subheader("Recent Events")
        if not events.empty:
            st.dataframe(events.tail(200), use_container_width=True)
        else:
            st.info("No events yet.")

    st.subheader("Agent Inspector")
    agent_dirs = sorted((run_dir / "agents").glob("A-*")) if (run_dir / "agents").exists() else []
    if agent_dirs:
        selected_agent = st.selectbox("Agent", agent_dirs, format_func=lambda p: p.name)
        workspace = selected_agent / "workspace"
        tabs = st.tabs(["Manifest", "Logs", "Feedback", "Audit", "Submission"])
        with tabs[0]:
            st.json(read_json(workspace / "manifest.json"))
        with tabs[1]:
            log_files = sorted((workspace / "logs").glob("*.jsonl")) if (workspace / "logs").exists() else []
            log_file = st.selectbox("Log file", log_files, format_func=lambda p: p.name) if log_files else None
            if log_file:
                st.dataframe(pd.DataFrame(read_jsonl(log_file)).tail(500), use_container_width=True)
        with tabs[2]:
            for file in sorted((workspace / "feedback").glob("*.json")):
                st.caption(file.name)
                st.json(read_json(file))
        with tabs[3]:
            for file in sorted((workspace / "audit").glob("*.json")):
                st.caption(file.name)
                st.json(read_json(file))
        with tabs[4]:
            for file in sorted((workspace / "submission").glob("*.json")):
                st.caption(file.name)
                st.json(read_json(file))


if __name__ == "__main__":
    main()

