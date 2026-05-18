from Inputs import Inputs_
from IA import Prompt_builder
from os import system

system("cls")

run = Inputs_()

parcours = run.inputs()
prompter = Prompt_builder(parcours)

print(prompter.GPT_send_request(prompter.create_prompt()))