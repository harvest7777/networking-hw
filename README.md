# Project 2: A Bite of Distributed Communication

## Task 1: Anycast (TCP)

```bash
cd anycast
docker compose up --build
```

In a separate terminal, sniff:
```
docker exec -it <container_id> tcpdump -i eth0 udp port 5000
```

In a separate terminal, run the client:

```bash
docker compose exec client python client.py
```

Run the client multiple times to observe different servers responding.

---

## Task 2: Multicast (UDP)

```bash
cd multicast
docker compose up --build
```

Receivers listen for 15 seconds then exit. Sender1 transmits immediately, sender2 transmits after 2 seconds.
