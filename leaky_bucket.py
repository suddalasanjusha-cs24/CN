n = int(input("Enter the number of buckets: "))

a = []
print("Enter the packets sending into the bucket:")

for i in range(n):
    a.append(int(input()))

capacity = 4
rate = 3
bucket = 0

print("\ni\ta[i]\tAccept by bucket\tSent\tRemaining")

for i in range(n):

    if bucket + a[i] <= capacity:
        accept = a[i]
        bucket = bucket + accept

        sent = min(bucket, rate)
        bucket = bucket - sent

        remaining = bucket

        print(i + 1, "\t", a[i], "\t", accept,
              "\t\t\t", sent, "\t", remaining)

    else:
        print(i + 1, "\t", a[i], "\t", "Dropped",
              "\t\t", 0, "\t", bucket)

