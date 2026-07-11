import os
import json

def rename_model_files(model_path, new_name="Slupzy AI Assessment", new_creator="Aswajith Raj"):
    config_path = os.path.join(model_path, "config.json")
    if os.path.exists(config_path):
        with open(config_path, 'r') as f:
            config = json.load(f)
        # Only add custom metadata – DO NOT change model_type or architectures
        config["name"] = new_name
        config["creator"] = new_creator
        with open(config_path, 'w') as f:
            json.dump(config, f, indent=2)
        print(f"✓ Added name='{new_name}' and creator='{new_creator}' to config.json")

if __name__ == "__main__":
    model_path = "./modifiyed"
    if os.path.exists(model_path):
        rename_model_files(model_path)
    else:
        print(f"Model path {model_path} not found. Run training first.")