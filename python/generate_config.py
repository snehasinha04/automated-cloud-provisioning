
import json
import subprocess
from pathlib import Path

# Locate the project folders
project_dir = Path(__file__).resolve().parent.parent
terraform_dir = project_dir / "terraform"

# LocalStack CLI path on Windows
lstk_path = r"C:\Users\SNEHA\AppData\Roaming\npm\lstk.cmd"

try:
    # Get Terraform outputs in JSON format
    result = subprocess.run(
        [
            lstk_path,
            "terraform",
            "output",
            "-json"
        ],
        cwd=terraform_dir,
        capture_output=True,
        text=True,
        check=True,
        shell=True
    )

    # Convert JSON output into Python dictionary
    terraform_outputs = json.loads(result.stdout)

    # Extract infrastructure details
    config = {
        "vpc_id": terraform_outputs["vpc_id"]["value"],
        "subnet_id": terraform_outputs["public_subnet_id"]["value"],
        "security_group_id": terraform_outputs["security_group_id"]["value"],
        "instance_id": terraform_outputs["instance_id"]["value"],
        "instance_state": terraform_outputs["instance_state"]["value"]
    }

    # Generate configuration file
    output_file = Path(__file__).resolve().parent / "infrastructure_config.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(config, file, indent=4)

    print("Infrastructure configuration generated successfully!")
    print(json.dumps(config, indent=4))
    print(f"\nConfiguration saved to: {output_file}")

except subprocess.CalledProcessError as error:
    print("Terraform command failed:")
    print(error.stderr)

except FileNotFoundError as error:
    print("Could not find the LocalStack CLI:")
    print(error)

except (KeyError, json.JSONDecodeError) as error:
    print("Could not read Terraform outputs:")
    print(error)
