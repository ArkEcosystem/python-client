from client.client import Client


def test_client():
    client = Client('http://127.0.0.1:4002')

    assert hasattr(client, 'connection')
    assert hasattr(client, 'api_nodes')
    assert hasattr(client, 'blockchain')
    assert hasattr(client, 'blocks')
    assert hasattr(client, 'commits')
    assert hasattr(client, 'evm')
    assert hasattr(client, 'node')
    assert hasattr(client, 'peers')
    assert hasattr(client, 'rounds')
    assert hasattr(client, 'transactions')
    assert hasattr(client, 'validators')
    assert hasattr(client, 'votes')
    assert hasattr(client, 'wallets')
