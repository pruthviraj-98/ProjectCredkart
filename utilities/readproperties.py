import configparser

config=configparser.RawConfigParser()

config.read("C:\\automation_last_project\\configuration\\config.ini")

class Readconfig:
    @staticmethod
    def geturl():
        url = config.get("common info","url")
        return url

    @staticmethod
    def getEmail_Address():
        Email_Address = config.get("common info",'Email_Address')
        return Email_Address


    @staticmethod
    def getPassword():
        Password = config.get("common info","Password")
        return Password


    @staticmethod
    def getFirst_Name():
        First_Name = config.get("common info","First_Name")
        return First_Name

    @staticmethod
    def getLast_Name():
        Last_Name = config.get("common info", "Last_Name")
        return Last_Name

    @staticmethod
    def getMobile_No():
        Mobile_No = config.get("common info", "Mobile_No")
        return Mobile_No

    @staticmethod
    def getAddress():
        Address = config.get("common info", "Address")
        return Address

    @staticmethod
    def getZIP_CODE():
        ZIP_CODE = config.get("common info", "ZIP_CODE")
        return ZIP_CODE



    @staticmethod
    def getOwner_Name():
        Owner_Name = config.get("common info", "Owner_Name")
        return Owner_Name

    @staticmethod
    def getCVV():
        CVV = config.get("common info", "CVV")
        return CVV









