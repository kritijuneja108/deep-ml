import numpy as np
def honest_score(predictions, answers, trained_on):
    predictions = np.array(predictions)
    answers = np.array(answers)
    trained_on = np.array(trained_on)
    bool_arr = predictions == answers
    reversed_matrix = 1 - trained_on
    test_total = len(reversed_matrix[reversed_matrix == 1])
    test = bool_arr * reversed_matrix
    test_correct = np.sum(test[test ==1])
    test_score = test_correct/test_total
    return test_score
