#Ejercicio 5 semana 4 

counter = 1
scores = []
approved_scores = 0 
disapproved_scores = 0
sum_values = 0
sum_disapproved = 0 
sum_approved = 0
disapproved_media = 0 
approved_media = 0 
scores_total = int(input("Insert the number of scores you have: "))

while counter <= scores_total:
    current_score = int(input(f"Insert score #{counter} ")) 
    scores.append(current_score)
    counter = counter + 1 
    sum_values = sum_values + current_score

total_media = sum_values / scores_total

for i in range(len(scores)):
    if scores[i] >= 70:
        sum_approved = sum_approved + scores[i]
        approved_scores = approved_scores + 1
        approved_media = sum_approved / approved_scores
    else: 
        sum_disapproved = sum_disapproved + scores[i]
        disapproved_scores = disapproved_scores +1

if sum_disapproved != 0:
    disapproved_media = sum_disapproved / disapproved_scores

print("The media of the scores is: ",total_media)
print("The media of the approved scores is: ",approved_media)
print("The media of the failed scores is: ",disapproved_media)
print("Total approved: ",approved_scores)
print("Total failed: ",disapproved_scores)