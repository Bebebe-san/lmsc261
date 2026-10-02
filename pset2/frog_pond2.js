const activities = ["babysit tadpoles", "flies for lunch", "tongue stretch", "swimming lesson"];
let activityIndex = prompt("put an activity number");
activityIndex = activityIndex % activities.lenght;
print(activities[activityIndex]);