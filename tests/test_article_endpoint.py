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
import os
from time import sleep

from models.user import User
from pywaclient.api import BoromirApiClient

if __name__ == '__main__':
    world_id = 'daae0a12-f3c3-4978-b571-b5313e3c1741'
    client = BoromirApiClient(
        name='TEST APPLICATION',
        url='https://gitlab.com/SoulLink/world-anvil-api-client',
        application_key=os.environ.get('WA_APPLICATION_KEY'),
        authentication_token=os.environ.get('WA_AUTH_TOKEN'),
        version='0.1.0'
    )
    user = User(client, client.user.authenticated_user_id)
    test_article_1 = client.article.put(
        {
            'title': 'Test Article Creation',
            'templateType': 'article',
            'world': {
                'id': world_id}
        }
    )
    test_article_2 = client.article.put(
        {
            'title': 'Test Article Creation 2',
            'templateType': 'article',
            'world': {
                'id': world_id}
        }
    )
    response_patch_article_2 = client.article.patch(
        test_article_2['id'],
        {
            'excerpt': 'This is an excerpt for an article.'
        }
    )

    full_test_article_2 = client.article.get(
        test_article_2['id'],
        2
    )

    assert full_test_article_2['excerpt'] == 'This is an excerpt for an article.'

    list_of_articles_without_category = client.article.post(
        world_id,
        "-1"
    )

    print(list_of_articles_without_category)

    client.article.delete(test_article_1['id'])
    client.article.delete(test_article_2['id'])
