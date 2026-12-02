import responses

from client.client import Client


def test_client():
    client = Client('http://127.0.0.1:4002')

    assert hasattr(client, 'connection') == True
    assert hasattr(client, 'api_nodes') == True
    assert hasattr(client, 'blockchain') == True
    assert hasattr(client, 'blocks') == True
    assert hasattr(client, 'commits') == True
    assert hasattr(client, 'contracts') == True
    assert hasattr(client, 'evm') == True
    assert hasattr(client, 'node') == True
    assert hasattr(client, 'peers') == True
    assert hasattr(client, 'receipts') == True
    assert hasattr(client, 'rounds') == True
    assert hasattr(client, 'tokens') == True
    assert hasattr(client, 'transactions') == True
    assert hasattr(client, 'validators') == True
    assert hasattr(client, 'votes') == True
    assert hasattr(client, 'wallets') == True


def test_client_switches_back_to_api_host_after_using_another_endpoint():
    responses.add(
        responses.POST,
        'http://127.0.0.1:4002/tx/api/transactions',
        json={'success': True},
        status=200
    )
    responses.add(
        responses.GET,
        'http://127.0.0.1:4002/api/wallets',
        json={'success': True},
        status=200
    )

    client = Client({
        'api': 'http://127.0.0.1:4002/api',
        'transactions': 'http://127.0.0.1:4002/tx/api',
        'evm': None,
    })
    client.transactions.create([{'random': 'data'}])
    client.wallets.all()

    assert len(responses.calls) == 2
    assert responses.calls[0].request.url == 'http://127.0.0.1:4002/tx/api/transactions'
    assert responses.calls[1].request.url == 'http://127.0.0.1:4002/api/wallets'
