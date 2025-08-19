import speedtest  # type: ignore

test = speedtest.Speedtest()

print("loading server list...")
test.get_best_server()
print("choosing best server...")
best_server = test.get_best_server()

print(f"Best server: {best_server['host']} located in {best_server['name']}, {best_server['country']}")

print("Testing download speed...")
download_speed = test.download() / 1048576  # Convert to Mbps
print(f"Download speed: {download_speed:.2f} Mbps")
print("Testing upload speed...")
upload_speed = test.upload() / 1048576  # Convert to Mbps
print(f"Upload speed: {upload_speed:.2f} Mbps")
print("Testing ping...")
ping = test.results.ping
print(f"Ping: {ping} ms")
print("Speed test completed successfully.")

