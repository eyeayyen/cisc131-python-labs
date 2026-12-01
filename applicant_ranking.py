"""
CISC 131 Lab 11 - Ian Olson and Henry Lee

Reads job applicants from a CSV file and ranks the top candidates by
overall GPA, major GPA, or a weighted custom score.
"""


def readcsv(filename):
    csv_file = open(filename, 'r', encoding="utf-8-sig")
    lines = csv_file.readlines()
    line_list = []
    for line in lines:
        line = line.strip("\n")
        line_list.append(line.split(","))
    csv_list = []
    for i in range(1, len(line_list)):
        item_dict = {}
        for j in range(len(line_list[i])):
            item_dict[line_list[0][j]] = line_list[i][j]
        csv_list.append(item_dict)
    csv_file.close()
    return csv_list


def addCustomScores(applicants):
    for applicant in applicants:
        custom_score = 10 * float(applicant["advanced_gpa"])
        custom_score += 8 * float(applicant["intermediate_gpa"])
        custom_score += 6 * float(applicant["intro_gpa"])
        custom_score += 4 * float(applicant["overall_gpa"])
        custom_score += 0.25 * float(applicant["years_experience"])
        applicant["custom_score"] = custom_score


def rankBy(applicants, key, top_n):
    temp_list = applicants[:]
    addCustomScores(temp_list)
    for i in range(len(temp_list) - 1):
        for j in range(i + 1, len(temp_list)):
            if float(temp_list[j][key]) > float(temp_list[i][key]):
                tmp = temp_list[i]
                temp_list[i] = temp_list[j]
                temp_list[j] = tmp
    return temp_list[:top_n]


def filterOverallGpa(applicants, top_n):
    return rankBy(applicants, "overall_gpa", top_n)


def filterMajorGpa(applicants, top_n):
    return rankBy(applicants, "major_gpa", top_n)


def filterCustomScore(applicants, top_n):
    return rankBy(applicants, "custom_score", top_n)


def main():
    choice = input("Enter '1' to filter based on Overall GPA, '2' to filter based on Major GPA, "
                   "or '3' to filter based on our Custom Score: ")
    ranking = []
    if choice == '1':
        ranking = filterOverallGpa(readcsv('applicants.csv'), 10)
    elif choice == '2':
        ranking = filterMajorGpa(readcsv('applicants.csv'), 10)
    elif choice == '3':
        ranking = filterCustomScore(readcsv('applicants.csv'), 10)
    else:
        print("Invalid choice.")
    for applicant in ranking:
        print(f"{applicant['fname']} {applicant['lname']} ({applicant['gender']}, {applicant['age']}): "
              f"Overall GPA = {applicant['overall_gpa']}, Major GPA = {applicant['major_gpa']}, "
              f"{applicant['years_experience']} Years Experience (Score = {applicant['custom_score']:.1f})")


main()
