#    Copyright 2020 Jonas Waeber
#
#    Licensed under the Apache License, Version 2.0 (the "License");
#    you may not use this file except in compliance with the License.
#    You may obtain a copy of the License at
#
#        http://www.apache.org/licenses/LICENSE-2.0
#
#    Unless required by applicable law or agreed to in writing, software
#    distributed under the License is distributed on an "AS IS" BASIS,
#    WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
#    See the License for the specific language governing permissions and
#    limitations under the License.
from typing import Dict, Any, Optional
from pywaclient.endpoints import Endpoint


class ArticleEndpoint(Endpoint):

    def __init__(self, client: 'AragornApiClient'):
        super().__init__(client)
        self.path = 'article/{0}'
        self.path_no_id = 'article'

    def get(self, identifier: str, granularity: int) -> Dict:
        """Get the metadata of a specific article.

        :param identifier:  The identifier of the article.
        :param granularity: The granularity is between -1 and 2. Determines the amount of information returned by the
                            api.
        :keyword *          Any other params for the request if necessary.
        :return:            Article metadata
        """
        return self._get_request(self.path.format(identifier), {'granularity': str(granularity)})

    def put(self, content: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Create a new article. Required parameters for the creation of this entity are "title", "templateType" and "world".

        {
            "title":"Article Title",
            "templateType":"article",
            "world":{
                "id": "{{worldId}}"
            }
        }

        :param content:     Metadata of the new article with at least he required fields.
        :return:            Metadata of the created article with the id.
        """
        return self._put_request(self.path_no_id, content)


    def patch(self, identifier: str, content: Dict[str, Any]) -> str:
        """
        Update (patch) the content of an article.

        {
            "authornotes":"This is the first draft of this article.",
            "prompt":{
                "id":"{{promptId}}"
            }
        }

        :param identifier:  The id of the article to be updated.
        :param content:     All the fields that should be updated.
        :return:            Metadata of the article.
        """
        return self._patch_request(self.path_no_id, {'id', identifier}, content)

    def post(self, world_id: str, category_id: str, limit: int = 50, offset: int = 0) -> Dict[str, Any]:
        """
        List all articles by a category given, filtered with a limit of entities shown and an offset.

        :param world_id:    The id of the world the articles should be returned from.
        :param category_id: The id of the category to return the articles from. To get articles without a category set
                            this value to -1.
        :param limit:       Determines how many articles are returned. Value between 1 and 50.
        :param offset:      Determines the offset at which articles are returned. Has to be a positive integer.
        :return:
        """
        return self._post_request(self.path_no_id,
                                  {'id': world_id},
                                  {'limit': limit, 'offset': offset, 'category': {'id': category_id}})

    def delete(self, identifier: str):
        """
        Delete an article.

        :param identifier:  The id of the article to be deleted.
        """
        self._delete_request(self.path.format(identifier))
