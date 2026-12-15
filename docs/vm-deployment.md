# VM Deployment

This guide describes how to run Baby Tools World on a Linux VM as a Docker container.

## Prerequisites

The VM needs:

- Linux
- Docker
- Git
- SSH access using a key or password
- TCP port `8000` open through the VM firewall and hosting provider

SSH and the website can use different ports. The SSH port is usually `22`. According to the project checklist, the website must be available at `<VM-IP>:8000`.

## 1. Connect to the VM

From a local Windows terminal:

```powershell
ssh <VM-USER>@<VM-IP>
```

If the VM uses a custom SSH port:

```powershell
ssh -p <SSH-PORT> <VM-USER>@<VM-IP>
```

If the VM uses an SSH key:

```powershell
ssh -i <PATH-TO-PRIVATE-KEY> <VM-USER>@<VM-IP>
```

For an Ed25519 key in PowerShell:

```powershell
ssh -i "$env:USERPROFILE\.ssh\id_ed25519" <VM-USER>@<VM-IP>
```

Use the private key with `-i`, never the `.pub` file.

Do not store VM credentials or SSH private keys in the repository.

## 2. Check Docker

After signing in:

```bash
docker --version
docker info
docker ps
```

If Docker is not installed, install Docker for the VM's Linux distribution. The official Docker installation guide is available at https://docs.docker.com/engine/install/.

If Docker requires `sudo`, add the current user to the Docker group:

```bash
sudo usermod -aG docker "$USER"
exit
```

Log in again, then verify:

```bash
docker ps
```

## 3. Prepare the Linux terminal

The most useful keyboard shortcuts are:

- Execute a command: <kbd>Enter</kbd>
- Copy selected text: <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>C</kbd>
- Paste text: <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>V</kbd>
- Cancel a running command: <kbd>Ctrl</kbd> + <kbd>C</kbd>
- Exit the SSH session: <kbd>Ctrl</kbd> + <kbd>D</kbd>

Some terminals also support copy and paste through the right-click menu.

## 4. Clone the repository

```bash
git clone https://github.com/C-L-A-Y-2-1/baby-tools-world.git
cd baby-tools-world
git checkout add-product-tags
git pull origin add-product-tags
```

Use `main` instead if the deployment should use the default branch:

```bash
git checkout main
git pull origin main
```

## 5. Create the VM environment configuration

Inside the project directory:

```bash
cp example.env src/.env
nano src/.env
```

Configure `ALLOWED_HOSTS` with the VM IP:

```text
ALLOWED_HOSTS=<VM-IP>,127.0.0.1,localhost
DEBUG=false
AUTHOR=
```

For example:

```text
ALLOWED_HOSTS=192.0.2.10,127.0.0.1,localhost
DEBUG=false
AUTHOR=
```

Replace `192.0.2.10` with the VM's actual IP address.

Save and close `nano`:

- Save: <kbd>Ctrl</kbd> + <kbd>O</kbd>, then <kbd>Enter</kbd>
- Exit: <kbd>Ctrl</kbd> + <kbd>X</kbd>

Do not commit `src/.env` to Git.

## 6. Build the Docker image

Run this command in the repository root:

```bash
docker build -t baby-tools-world:vm .
```

The Docker build installs dependencies and packages the current project files into the image.

## 7. Start the container

```bash
docker run -d \
  --name baby-tools-world \
  --restart unless-stopped \
  --env-file src/.env \
  -p 8000:8000 \
  baby-tools-world:vm
```

The port mapping means:

- `8000`: externally accessible port on the VM
- `8000`: Django server port inside the container

The container must remain running after SSH disconnects. `--restart unless-stopped` also restarts it automatically after a VM reboot.

## 8. Verify the application

Check the container and logs:

```bash
docker ps
docker logs --tail 50 baby-tools-world
```

Check the application locally:

```bash
curl -I http://127.0.0.1:8000/
```

A response containing `HTTP/1.1 200 OK` means that the application is responding.

Open the website in a browser:

```text
http://<VM-IP>:8000/
```

Open Django Admin at:

```text
http://<VM-IP>:8000/admin/
```

## 9. Open the firewall port

If the website works locally but cannot be reached externally, open port `8000`.

With UFW:

```bash
sudo ufw allow 8000/tcp
sudo ufw status
```

The hosting provider's firewall or security rules must also allow inbound TCP traffic on port `8000`.

## 10. Seed the database

The Docker entrypoint runs migrations automatically. Categories and products must be created separately with the seed command:

```bash
docker exec baby-tools-world python manage.py seed_db
docker restart baby-tools-world
```

Verify the database count:

```bash
docker exec baby-tools-world python manage.py shell -c "from products.models import Category, Product; print(Category.objects.count(), Product.objects.count())"
```

The result should show `4` categories and `15` products.

## 11. Create a persistent database and media directory

The container's database and uploaded media can be lost when the container is removed. Create persistent directories and a database file on the VM:

```bash
sudo mkdir -p /opt/baby-tools-world/media
sudo touch /opt/baby-tools-world/db.sqlite3
sudo chown -R "$USER":"$USER" /opt/baby-tools-world
sudo chmod 755 /opt/baby-tools-world
sudo chmod 755 /opt/baby-tools-world/media
sudo chmod 664 /opt/baby-tools-world/db.sqlite3
```

Remove the existing container and start it with persistent volumes:

```bash
docker rm -f baby-tools-world

docker run -d \
  --name baby-tools-world \
  --restart unless-stopped \
  --env-file src/.env \
  -p 8000:8000 \
  -v /opt/baby-tools-world/db.sqlite3:/app/src/db.sqlite3 \
  -v /opt/baby-tools-world/media:/app/src/media \
  baby-tools-world:vm
```

Run migrations and seed the persistent database:

```bash
docker exec baby-tools-world python manage.py migrate
docker exec baby-tools-world python manage.py seed_db
docker restart baby-tools-world
```

## 12. Create an admin superuser

Interactive creation:

```bash
docker exec -it baby-tools-world python manage.py createsuperuser
```

If the terminal does not support interactive input, create the superuser from Django shell:

```bash
docker exec baby-tools-world python manage.py shell -c "from django.contrib.auth import get_user_model; U=get_user_model(); U.objects.filter(username='ADMIN_USERNAME').exists() or U.objects.create_superuser('ADMIN_USERNAME','ADMIN_EMAIL','ADMIN_PASSWORD')"
```

Replace `ADMIN_USERNAME`, `ADMIN_EMAIL`, and `ADMIN_PASSWORD` with real values. Do not commit the password to Git or store it in the README.

The credentials should be sent only as a private comment in the project submission system.

## 13. Manage the container

View running containers:

```bash
docker ps
```

Follow logs:

```bash
docker logs -f baby-tools-world
```

Stop the container:

```bash
docker stop baby-tools-world
```

Start the container again:

```bash
docker start baby-tools-world
```

Remove the container:

```bash
docker rm -f baby-tools-world
```

Remove the image after no container uses it:

```bash
docker rmi baby-tools-world:vm
```

## 14. Update the deployment

After pushing new commits:

```bash
cd ~/baby-tools-world
git pull origin add-product-tags
docker build -t baby-tools-world:vm .
docker rm -f baby-tools-world
docker run -d \
  --name baby-tools-world \
  --restart unless-stopped \
  --env-file src/.env \
  -p 8000:8000 \
  -v /opt/baby-tools-world/db.sqlite3:/app/src/db.sqlite3 \
  -v /opt/baby-tools-world/media:/app/src/media \
  baby-tools-world:vm
docker exec baby-tools-world python manage.py migrate
docker exec baby-tools-world python manage.py seed_db
```

`seed_db` skips existing categories and products, so it can be run again safely.

## Troubleshooting

### DisallowedHost

Check `src/.env`:

```bash
grep ALLOWED_HOSTS src/.env
```

The VM IP must be included in `ALLOWED_HOSTS`. Restart the container after changing the file:

```bash
docker restart baby-tools-world
```

### Port `8000` is already in use

Check which process uses the port:

```bash
sudo ss -ltnp | grep 8000
docker ps
docker ps -a
```

If an old container is using the name or port, remove it:

```bash
docker rm -f baby-tools-world
```

Do not start the application on an arbitrary port if the checklist requires `<VM-IP>:8000`. Stop or reconfigure the conflicting service first.

### The container exits immediately

Inspect the logs:

```bash
docker logs baby-tools-world
docker ps -a
```

Typical causes include an invalid environment file, migration errors, incorrect volume paths, or a Docker build failure.

### Docker requires sudo

```bash
sudo usermod -aG docker "$USER"
exit
```

Log in again to refresh the user's Docker group membership.
