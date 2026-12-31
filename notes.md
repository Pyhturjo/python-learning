# My Python Notes

## Day 1

- `input()` always gives a string. Use `int()` for a number.
- `=` stores a value. `==` compares two values.
- `>` does not include the number. `>=` does.
- Many `if`s: Python checks all of them.
- `if` / `elif`: Python stops at the first true one.
- A comma in `print()` adds a space by itself.
- Always test the edge numbers, like 17 and 18.
- Read the last line of an error first.

### Shell
`pwd`, `cd`, `ls`, `mkdir`, `touch`, `cat`, `mv`

### Git
- `git status`: what changed
- `git add`, `git commit`: save on my computer
- `git push`: send to GitHub
- `git pull --rebase`: get changes from GitHub first

**Hardest for me:**



## Day 2: for loops
- input() always gives a string, so use int()
- range(1, 5) gives 1, 2, 3, 4. It stops before the last number
- To include n: range(1, n + 1)
- Running total: start total = 0, add inside the loop, print after it
- Lines with 4 spaces are inside the loop and repeat



## Day 3 (27 Dec)
- for: I know how many times. while: I don't know
- while repeats as long as the condition is true
- break stops the loop. while True needs a break
- input() gives text. Use int() every time I ask for a number
- "8" and 8 are not equal
- Ctrl + C stops a program
- count += 1 is the same as count = count + 1
- f-string: print(f"You have {count} apples")
- random.randint(1, 20) includes 20


## Day 4: Functions
- def saves the code. Calling the function runs it.
- Parameter = name in the def line. Argument = actual value in the call.
- print shows a value. return gives it back and ends the function.
- No return means None comes back.
- break ends the loop.
- Lines that repeat must be further right than while.
- Ask with input() first, then check with if.
- "80" * 3 is 808080, so use int(input()) for numbers.
- New commands: cp, cd .., code file, git add .

## Day 5 - Lists
- `in` checks if something is in a list: `"fish" in foods` gives True or False
- "Fish" and "fish" are different, so use `name = name.lower()`
- Strings have `.lower()`, lists have `.append()`
- An empty list is `[]`. Put it before the loop
- After a loop, the variable keeps the last item
- `break` leaves the loop immediately. Lines below it don't run
- print shows a value, return gives it back. No return means None
- Git: status, add, `commit -m "message"`, push
- F2 in VS Code renames a variable everywhere