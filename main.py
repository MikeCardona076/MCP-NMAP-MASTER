from services.clasemaestra import MikeNmap

mike = MikeNmap("127.0.0.1")

print(mike.scan_all_hosts())
print(mike.state_mike())