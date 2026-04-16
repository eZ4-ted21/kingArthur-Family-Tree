
class SearchPath:
    def __init__(self):
        pass

    def find_path(self, data:dict, target_key:str, path=None) -> list | None:
        """
        :param data: the family tree
        :param target_key: the target name of a person on the family tree
        :param path: can be None or a list of paths for the target name on the family tree
        :return: list of key to get into the target person on the family tree
        """
        try:
            if path is None:
                path = []

            if isinstance(data, dict):
                for key, value in data.items():
                    if key == target_key:
                        return path + [key]
                    result = self.find_path(value, target_key, path + [key])
                    if result:
                        return result
        except Exception as e:
            print(e)

    def find_person(self, data, name) -> dict | None:
        """
        :param data: the family tree
        :param name: the target name to be searched in the family tree
        :return: data of the target person on the family tree
        """
        try:
            if isinstance(data, dict):
                for key, value in data.items():
                    if key == name:
                        return value
                    result = self.find_person(value, name)
                    if result:
                        return result
        except Exception as e:
            print(e)