import requests, time

urls = [
	"https://sxcontent9668.azureedge.us/cms-assets/starship_tracker_public.json",
	"https://sxcontent9668.blob.core.usgovcloudapi.net/cms-assets/starship_tracker_public.json",
	"https://content.spacex.com/cms-assets/starship_tracker_public.json"
]

tgt = "data/data-flight-16.txt"

run_every = 10.0-1.0	# sec	1
log_every = 30.0	# sec	3

# 3h, 6h is limit
run_for = 120	#3600*3 #35 #60 #210 #000 #18000	#21000		#18000		#28800		# end script after x sec	10	295


def do_it(url):
	text = ""
	try:
		t1 = time.time()
		code = -1
		headers = {}
		success = False
		error = []
		r = None
		try:
			r = requests.get(url)
			code = r.status_code
			headers = str(r.headers).replace('"', "[quote]")
			success = True
		except Exception as e:
			error = str([str(type(e)), str(e.args), str(e)]).replace('"', "[quote]")
		t2 = time.time()
		data = r.text if r != None else "<NO DATA>"
		debug = "{" + f'''"time_1":{str(t1)},"time_2":{str(t2)},"status_code":{str(code)},"headers":"{str(headers)}","success":"{str(success)}","error":"{str(error)}"''' + "}"
		text += "URL = " + url + "\nDEBUG = " + debug + "\nDATA = " + data + "\nEND DATA"
	except Exception as e:
		text += "Error: " + str(e) + " at " + str(time.time())

	return text

def log(data):
	with open(tgt, "a") as f:
		f.write(data + "\n")


def main():
	t = time.time()

	#last_text = ""

	while time.time() <= t + run_for:	#True:
		text = ""

		t_loop_start = time.time()

		while time.time() <= t_loop_start + log_every:
			print("run")
			new_text = ""
			for url in urls:
				new_text += do_it(url) + "\n\n\n\n"

			#if new_text != last_text:
			#	text += do_it()
			text += new_text
			text += "\n\n--\n\n"
			time.sleep(run_every)

		print("log")

		log(text)

main()








