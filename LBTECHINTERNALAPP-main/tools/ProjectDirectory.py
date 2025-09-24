import os

# Function to generate Markdown list of directories and files
def generate_directory_list(path, depth=0):
    # Get the list of directories and files in the current path
    entries = os.listdir(path)

    # Sort the entries alphabetically
    entries.sort()

    # Initialize Markdown list
    markdown_list = ""

    for entry in entries:
        entry_path = os.path.join(path, entry)
        if os.path.isdir(entry_path):
            # If it's a directory, add it to the list and recurse into it
            markdown_list += "  " * depth + "- " + entry + "/\n"
            markdown_list += generate_directory_list(entry_path, depth + 1)
        else:
            # If it's a file, add it to the list
            markdown_list += "  " * depth + "- " + entry + "\n"

    return markdown_list

# Specify the root directory of your project
root_directory = "../"

# Generate the Markdown content
markdown_content = generate_directory_list(root_directory)

# Write the Markdown content to a file
output_file = "directory_structure.md"
with open(output_file, "w") as f:
    f.write(markdown_content)

print(f"Directory structure saved to {output_file}")
