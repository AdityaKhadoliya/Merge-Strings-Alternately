def mergeAlternately(word1, word2):
    result = []
    i = 0
    # Loop until the end of the longer word
    
    while i < len(word1) or i < len(word2):

    # At each steps: if there is a character left in word1/2, append it to the result.    
        
        if i < len(word1):
            result.append(word1[i])
        if i < len(word2):
            result.append(word2[i])
        i += 1

    # After the loop, combine the list of characters into a string using ''.join(result).   
    return ''.join(result)

print(mergeAlternately("abc","pqr"))