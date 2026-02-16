
def greet(name):
    return f"Hello, {name}"


def evaluate_scores(scores):
    num_subjects = len(scores)
    average_score = sum(scores) / num_subjects
    return num_subjects, average_score


def check_result(average_score):
    if average_score >= 50:
        return "Pass"
    else:
        return "Fail"

def main():
    
    student_name = input("Enter student name: ")
   
    scores_input = input("Enter scores : ")
    scores = [float(score.strip()) for score in scores_input.split(",")]

    
    greeting = greet(student_name)
    num_subjects, average_score = evaluate_scores(scores)
    result = check_result(average_score)

   
    print(greeting)
    print(f"Subjects: {num_subjects}")
    print(f"Average Score: {average_score:.1f}")
    print(f"Result: {result}")


main()