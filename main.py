import os
import pathlib

import anthropic

from agent_loop import run_agent


def load_config():
    yaml_path = pathlib.Path("config.yaml")
    if not yaml_path.exists():
        raise SystemExit("config.yaml not found")
    return yaml_path.read_text(encoding="utf-8")


def build_model():
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise SystemExit("ANTHROPIC_API_KEY environment variable is not set")
    client = anthropic.Anthropic(api_key=api_key)

    class ModelWrapper:
        def generate(self, prompt: str) -> str:
            response = client.messages.create(
                model="claude-opus-4-6",
                max_tokens=4096,
                messages=[{"role": "user", "content": prompt.strip()}]
            )
            return next(b.text for b in response.content if b.type == "text")

    return ModelWrapper()


def main():
    config_text = load_config()
    print("Loaded config:\n", config_text)

    model = build_model()
    run_agent(model)


if __name__ == "__main__":
    main()
