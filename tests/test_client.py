import responses

from client.client import Client


def test_client():
    client = Client('http://127.0.0.1:4002')

    assert hasattr(client, 'connection')
    assert hasattr(client, 'api_nodes')
    assert hasattr(client, 'blockchain')
    assert hasattr(client, 'blocks')
    assert hasattr(client, 'commits')
    assert hasattr(client, 'contracts')
    assert hasattr(client, 'evm')
    assert hasattr(client, 'node')
    assert hasattr(client, 'peers')
    assert hasattr(client, 'receipts')
    assert hasattr(client, 'rounds')
    assert hasattr(client, 'tokens')
    assert hasattr(client, 'transactions')
    assert hasattr(client, 'validators')
    assert hasattr(client, 'votes')
    assert hasattr(client, 'wallets')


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
