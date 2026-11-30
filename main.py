from sorting import merge_sort
from knapsack import knapsack

parcels=[
    {"id":"P1","weight":5,"priority":3,"deadline":12,"value":50},
    {"id":"P2","weight":3,"priority":5,"deadline":10,"value":40},
    {"id":"P3","weight":4,"priority":4,"deadline":11,"value":60},
    {"id":"P4","weight":2,"priority":2,"deadline":14,"value":30},
    {"id":"P5","weight":6,"priority":5,"deadline":9,"value":80},
    {"id":"P6","weight":3,"priority":1,"deadline":15,"value":20}
]

capacity=10

print("INTELLIGENT COURIER PLANNING SYSTEM")

print("\nOriginal Parcels:")
for p in parcels:
    print(p)

sorted_parcels=merge_sort(parcels)

print("\nSorted Parcels:")
for p in sorted_parcels:
    print(p)

dp,selected=knapsack(sorted_parcels,capacity)

print("\nSelected Parcels:")

total_weight=0

for p in selected:
    print(p["id"],"Weight:",p["weight"],"Value:",p["value"])
    total_weight+=p["weight"]

print("\nTotal Weight:",total_weight,"kg")
print("Vehicle Capacity:",capacity,"kg")
print("Maximum Delivery Value:",dp[len(parcels)][capacity])

print("\nDP Table:")

for row in dp:
    print(row)