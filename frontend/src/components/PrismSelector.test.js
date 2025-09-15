import React from 'react';
import { render, screen } from '@testing-library/react';
import PrismSelector from './PrismSelector';

beforeEach(() => {
  // Mock the fetch function before each test
  global.fetch = jest.fn(() =>
    Promise.resolve({
      ok: true,
      json: () => Promise.resolve({
        plugins: {
          rectangular: { name: 'rectangular', parameters: { length: 'Length', width: 'Width', height: 'Height' } },
          cylinder: { name: 'cylinder', parameters: { radius: 'Radius', height: 'Height' } },
        },
      }),
    })
  );
});

describe('PrismSelector', () => {
  it('renders the shape selector and parameter inputs', async () => {
    const selection = { shape: 'rectangular', params: { length: 2, width: 1, height: 1 } };
    
    render(
      <PrismSelector
        selection={selection}
        onShapeChange={() => {}}
        onParamsChange={() => {}}
      />
    );

    // Check that the shape selector is rendered
    // Wait for the async fetchPlugins to complete and the component to re-render
    await screen.findByText('Refresh'); // A stable element to wait for

    expect(screen.getByLabelText('Shape')).toBeInTheDocument();

    // It should initially display with the default rectangular option
    const rectangularOption = await screen.findByRole('option', { name: 'rectangular' });
    expect(rectangularOption.selected).toBe(true);
    
    // Check for the parameter inputs
    expect(screen.getByLabelText('Length')).toBeInTheDocument();
    expect(screen.getByLabelText('Width')).toBeInTheDocument();
    expect(screen.getByLabelText('Height')).toBeInTheDocument();
  });
});

