from recon.config import Config

config = Config(
    target="machine.htb",
    ip="10.10.11.20"
)

print(config)
print(config.target)
print(config.ip)