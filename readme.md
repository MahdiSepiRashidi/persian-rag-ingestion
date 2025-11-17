# To setup the project after cloning
install latest python
pip install uv
uv sync

# install libreoffice
for windows local developers, install libreoffice and let it be in the program files

# setup docker containers for weaviate and minio on windows
install docker desktop and run it
docker compose up -d

# create non-root-user for minio
login to minio container on port 9000 default with root user password in .env
create non-root-user with password using mc tool (cli for minio)
add username password to .env

# run the main.py
uv run main.py

# name conversion
ClassNameType
module_files
public_function_and_method_names
_private_function_and_method_names
variable_names
public_property_names
_private_property_name
CONSTANT_NAMES




