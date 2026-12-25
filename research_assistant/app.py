from flask import Flask, jsonify, request

from research_assistant.workflow.graph import (
    build_research_graph,
)


def create_app():

    app = Flask(__name__)

    research_graph = build_research_graph()

    @app.route("/")
    def home():

        return jsonify(
            {
                "project": "Autonomous Multi-Agent AI Research Assistant",
                "version": "0.2.0",
                "status": "running",
            }
        )

    @app.route("/health")
    def health():

        return jsonify({"status": "healthy"}), 200

    @app.route("/api/research", methods=["POST"])
    def research():

        data = request.get_json(silent=True) or {}

        topic = data.get("topic", "").strip()

        if not topic:
            return jsonify({"error": "Research topic is required."}), 400

        if len(topic) > 500:
            return jsonify({"error": "Research topic must be 500 characters or fewer."}), 400

        try:
            result = research_graph.invoke(
                {
                    "topic": topic,
                    "sources": [],
                    "analysis": "",
                    "verification": "",
                    "report": "",
                    "errors": [],
                }
            )

            return jsonify(
                {
                    "topic": result["topic"],
                    "sources": result["sources"],
                    "analysis": result["analysis"],
                    "verification": result["verification"],
                    "report": result["report"],
                }
            ), 200

        except Exception:
            app.logger.exception("Research workflow failed")

            return jsonify({"error": "Research workflow failed. Check server logs."}), 500

    return app


app = create_app()
