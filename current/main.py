from stream import Stream

stream = Stream("/dev/pts/1")
stream.run_generator()   # starts the infinite generator loop
