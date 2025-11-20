def userIDEntry():
  ID_attempts = 0
  validID = False
  print ("Enter ID:")
  while validID == False and ID_attempts < 3:
    userID = input()
    customerID = open('Customers.txt', 'r')
    for customers in customerID:
      ID = customers.split(" ")
      if ID[0].strip() == userID:
        validID = True
    customerID.close()
    if validID == False:
      ID_attempts += 1
      if ID_attempts == 3:
        print("Access Denied, too many failed attemps.")
      else:
        print("Invalid ID, please re-enter:")
  return validID

def userPasswordEntry():
  Password_attempts = 0
  validPassword = False
  print ("Enter Password:")
  while validPassword == False and Password_attempts < 3:
    userPassword = input()
    customerPassword = open('Customers.txt', 'r')
    for customers in customerPassword:
      Password = customers.split(" ")
      if Password[1].strip() == userPassword:
        validID = True
    customerPassword.close()
    if validPassword == False:
      Password_attempts += 1
      if Password_attempts == 3:
        print("Access Denied, too many failed attemps.")
      else:
        print("Invalid Password, please re-enter:")
  return validPassword

ID_allowed = userIDEntry()
Password_allowed = userPasswordEntry()
print("Access Allowed: ID:", ID_allowed,"Password:", Password_allowed)
