def main():
    todos = []
    while True:
        cmd = input('Enter command (add/list/remove/quit): ').strip().lower()
        if cmd == 'add':
            item = input('Enter todo: ').strip()
            todos.append(item)
            print('Added.')
        elif cmd == 'list':
            if not todos:
                print('No todos.')
            else:
                for idx, t in enumerate(todos, 1):
                    print(f'{idx}. {t}')
        elif cmd == 'remove':
            idx = int(input('Enter index to remove: ')) - 1
            if 0 <= idx < len(todos):
                removed = todos.pop(idx)
                print(f'Removed {removed}')
            else:
                print('Invalid index')
        elif cmd == 'quit':
            break
        else:
            print('Unknown command')
if __name__ == '__main__':
    main()
