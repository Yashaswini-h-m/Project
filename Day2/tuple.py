#import modules
#config_Files=<module>.fx
config_Files=('/etc/f1', '/etc/f2','/etc/f3','/etc/f4')
#delete 1st index
#appending a new file to the tuple
#modify 0th index /etc/hosts

config_Files=list(config_Files)
del config_Files[1]
config_Files.append('/etc/f5')
config_Files[0]='/etc/hosts'
config_Files=tuple(config_Files)
print(config_Files)
