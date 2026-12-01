class DotException(Exception):
    pass
class AtTheRateException(Exception):
    pass
class DomainException(Exception):
    pass 

def email(email):
    if  email.count("@")!=1:
        raise AtTheRateException(" Invalid @ usage")

    if email.count(".")!=1:
      raise DotException(" Invalid Dot usage")

    domain = email.split(".")[1]
    if domain not in ("in","com","net","biz") :
      
        raise DomainException("Invalid Domain")

        
em = input("Enter your email address :")
try:
    email(em)
except (DotException,AtTheRateException,DomainException) as e:
    print(e)
else:
    print("Valid email address")    